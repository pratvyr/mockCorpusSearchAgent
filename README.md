# Mock Corpus Search Agent

BM25 search over a built-in mock corpus with an inverted index and phrase bonus. No web access; swap the corpus for real documents later.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
{
  "query": "deep sleep current",
  "hits": [
    {
      "id": "d1",
      "title": "ESP32 deep sleep",
      "score": 4.614
    },
    {
      "id": "d2",
      "title": "Battery sizing",
      "score": 0.905
    }
  ],
  "audit": [
    "mock corpus: 5 docs",
    "BM25 k1=1.2 b=0.75",
    "no network"
  ]
}
```

## Files

- `mock_corpus_search_agent.py` — core logic
- `main.py` — CLI
- `sample_corpus.json` — sample input
- `tests/test_mock_corpus_search_agent.py` — unit tests (7 passing)
- `REPORT.md` — build report
