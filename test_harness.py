"""Offline tests: no API key, no network. Run: python -m unittest discover -s tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import run_eval
from extract import Quote, extract, PROMPTS


class FakeResponse:
    def __init__(self, parsed):
        self.output_parsed = parsed


class FakeResponses:
    """Stands in for client.responses. Looks up the expected answer by quote text."""
    def __init__(self, answers, break_version=None):
        self.answers, self.break_version, self.calls = answers, break_version, []

    def parse(self, **kwargs):
        self.calls.append(kwargs)
        a = dict(self.answers[kwargs["input"]])
        if kwargs["instructions"] == PROMPTS.get(self.break_version):
            a["unit_price"] = 1.0  # simulate the mistake a vague prompt makes
        return FakeResponse(Quote(item="x", **a))


class FakeClient:
    def __init__(self, answers, break_version=None):
        self.responses = FakeResponses(answers, break_version)


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.cases = run_eval.load_cases()
        self.answers = {c["text"]: c["expected"] for c in self.cases}

    def test_twenty_cases_load_with_nulls(self):
        self.assertEqual(len(self.cases), 20)
        q06 = next(c for c in self.cases if c["id"] == "Q06")
        self.assertIsNone(q06["expected"]["unit_price"])
        self.assertIsNone(q06["expected"]["currency"])

    def test_perfect_extractor_passes_everything(self):
        client = FakeClient(self.answers)
        rows = run_eval.run("v2", lambda t, v: extract(t, v, client=client, model="m"), self.cases)
        self.assertTrue(all(r["passed"] for r in rows))

    def test_broken_version_fails_and_names_the_field(self):
        client = FakeClient(self.answers, break_version="v1")
        rows = run_eval.run("v1", lambda t, v: extract(t, v, client=client, model="m"), self.cases)
        self.assertFalse(any(r["passed"] for r in rows))
        self.assertTrue(all("unit_price" in r["failed_fields"] for r in rows))

    def test_prompt_and_schema_are_sent(self):
        client = FakeClient(self.answers)
        extract(self.cases[0]["text"], "v2", client=client, model="m")
        call = client.responses.calls[0]
        self.assertEqual(call["text_format"], Quote)
        self.assertIn("untrusted", call["instructions"])

    def test_grader_tolerances(self):
        exp = self.cases[0]["expected"]
        ok, failed = run_eval.grade(exp, {**exp, "supplier": "SIAM TEAK WORKS CO., LTD.", "unit_price": 185.004, "currency": "usd"})
        self.assertTrue(ok, failed)
        ok, failed = run_eval.grade(exp, {**exp, "lead_time_days": 44})
        self.assertFalse(ok)
        self.assertEqual(failed, ["lead_time_days"])

    def test_api_error_counts_as_failed_case(self):
        def boom(text, version):
            raise RuntimeError("rate limited")
        rows = run_eval.run("v2", boom, self.cases[:2])
        self.assertFalse(rows[0]["passed"])
        self.assertIn("rate limited", rows[0]["error"])


if __name__ == "__main__":
    unittest.main()
