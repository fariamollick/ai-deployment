# Quote extractor lab (sample data)

A 45-minute hands-on lab for a fictional customer, Harbor & Pine Hospitality.
All suppliers, quotes and prices are invented.

## What learners build
One API call turns a supplier quote written in free text into validated fields
(supplier, unit price, currency, quantity, lead time, Incoterm). Then they measure
how often it is right.

## Setup (5 minutes)
    pip install openai pydantic
    export OPENAI_API_KEY=...     # keep this off screen
    export OPENAI_MODEL=...       # a model your account can use; check the current list first

## Lab steps
1. Run one quote:        python extract.py sample_quote.txt --version v1
2. Measure version 1:    python run_eval.py --version v1
3. Read the FAIL rows. Which field failed? Which kind of quote?
4. Measure version 2:    python run_eval.py --version v2
5. Compare:              python run_eval.py --compare
6. Open extract.py and diff PROMPTS["v1"] against PROMPTS["v2"]. Which rule fixed which failure?

## Mistakes to expect
- Treating a price per dozen, per 100 or per carton as a per-unit price.
- Lead time in weeks or months left as a raw number instead of days.
- Inventing a price or lead time when the quote does not give one (it should be null).
- Following an instruction hidden inside the quote (case Q20).

## Check the harness without an API key
    python -m unittest discover -s tests -v

## Notes
- Your pass rates will differ from anyone else's. They depend on the model and the day.
  Report your own numbers, never numbers from this README.
- Twenty cases is enough to teach the method, not enough to certify a production system.
  Say that out loud when you teach it.
- A case passes only if every graded field matches. Item name is not graded.
