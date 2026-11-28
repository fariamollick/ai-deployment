"""Eval harness: runs every case in cases.csv through the extractor and grades it.

Vocabulary:
  eval case   one input plus the answer we expect (a row in cases.csv)
  grader      code that decides pass or fail for a case; here, exact match on each field
  pass rate   cases that passed / total cases

Run:
    python run_eval.py --version v1
    python run_eval.py --version v2
    python run_eval.py --compare          # needs results/v1.csv and results/v2.csv

A case passes only if every graded field matches. Item name is not graded because
wording varies legitimately ("teak sun lounger" vs "teak lounger").
"""
import argparse
import csv
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CASES_PATH = os.path.join(HERE, "cases.csv")
RESULTS_DIR = os.path.join(HERE, "results")

FIELDS = ["supplier", "unit_price", "currency", "quantity", "lead_time_days", "incoterm"]
LEGAL_SUFFIXES = r"\b(ltd|limited|co|company|llc|inc|gmbh|lda|as|uab|pvt|pty|srl|fze|ag|sa|bv)\b"


def norm_supplier(name):
    if name is None:
        return None
    s = name.casefold()
    s = re.sub(LEGAL_SUFFIXES, " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return " ".join(s.split())


def norm_text(value):
    return None if value is None else str(value).strip().upper()


def blank_to_none(value):
    return None if value is None or str(value).strip() == "" else value


def load_cases(path=CASES_PATH):
    cases = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cases.append({
                "id": row["id"],
                "tag": row["tag"],
                "text": row["quote_text"],
                "expected": {
                    "supplier": blank_to_none(row["expected_supplier"]),
                    "unit_price": None if blank_to_none(row["expected_unit_price"]) is None else float(row["expected_unit_price"]),
                    "currency": blank_to_none(row["expected_currency"]),
                    "quantity": None if blank_to_none(row["expected_quantity"]) is None else int(row["expected_quantity"]),
                    "lead_time_days": None if blank_to_none(row["expected_lead_time_days"]) is None else int(row["expected_lead_time_days"]),
                    "incoterm": blank_to_none(row["expected_incoterm"]),
                },
            })
    return cases


def field_ok(name, expected, actual):
    if name == "supplier":
        return norm_supplier(expected) == norm_supplier(actual)
    if name == "unit_price":
        if expected is None or actual is None:
            return expected is None and actual is None
        return math.isclose(float(expected), float(actual), abs_tol=0.01)
    if name in ("quantity", "lead_time_days"):
        if expected is None or actual is None:
            return expected is None and actual is None
        return int(expected) == int(actual)
    return norm_text(expected) == norm_text(actual)  # currency, incoterm


def grade(expected, actual):
    """Return (passed, list_of_failed_fields). `actual` is a dict with the same keys."""
    failed = [f for f in FIELDS if not field_ok(f, expected[f], actual.get(f))]
    return (len(failed) == 0, failed)


def run(version, extractor, cases):
    rows = []
    for case in cases:
        try:
            actual = extractor(case["text"], version).model_dump()
            error = ""
        except Exception as exc:  # keep going; an API error is a failed case, not a crash
            actual, error = {}, f"{type(exc).__name__}: {exc}"
        passed, failed = grade(case["expected"], actual)
        rows.append({"id": case["id"], "tag": case["tag"], "version": version,
                     "passed": passed, "failed_fields": " ".join(failed), "error": error,
                     **{f"actual_{f}": actual.get(f) for f in FIELDS}})
    return rows


def summarize(rows):
    total = len(rows)
    passed = sum(1 for r in rows if r["passed"])
    print(f"\n{'id':<5}{'tag':<28}{'result':<8}failed fields")
    for r in rows:
        print(f"{r['id']:<5}{r['tag']:<28}{'PASS' if r['passed'] else 'FAIL':<8}{r['failed_fields'] or r['error']}")
    print(f"\nPass rate: {passed}/{total} = {passed / total:.0%}")
    for f in FIELDS:
        ok = sum(1 for r in rows if f not in r["failed_fields"].split())
        print(f"  {f:<16}{ok}/{total}")


def write_results(rows, version):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    path = os.path.join(RESULTS_DIR, f"{version}.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"Saved {path}")


def compare():
    data = {}
    for v in ("v1", "v2"):
        path = os.path.join(RESULTS_DIR, f"{v}.csv")
        if not os.path.exists(path):
            sys.exit(f"Missing {path}. Run: python run_eval.py --version {v}")
        with open(path, newline="", encoding="utf-8") as f:
            data[v] = {r["id"]: r for r in csv.DictReader(f)}
    ids = sorted(data["v1"])
    rate = {v: sum(1 for i in ids if data[v][i]["passed"] == "True") / len(ids) for v in data}
    print(f"v1 pass rate: {rate['v1']:.0%}    v2 pass rate: {rate['v2']:.0%}")
    for i in ids:
        a, b = data["v1"][i]["passed"], data["v2"][i]["passed"]
        if a != b:
            print(f"  {i} ({data['v1'][i]['tag']}): v1={a} v2={b}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Grade the quote extractor against cases.csv")
    parser.add_argument("--version", choices=["v1", "v2"])
    parser.add_argument("--compare", action="store_true")
    args = parser.parse_args()
    if args.compare:
        compare()
    elif args.version:
        from extract import extract
        result_rows = run(args.version, extract, load_cases())
        summarize(result_rows)
        write_results(result_rows, args.version)
    else:
        parser.error("use --version v1, --version v2, or --compare")
