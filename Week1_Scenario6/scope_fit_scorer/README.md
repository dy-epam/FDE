# scope_fit_scorer

Deterministic, embedding-based scope-fit scorer for the desk-review agent (iteration 1). Uses `sentence-transformers/all-MiniLM-L6-v2` for cosine-similarity retrieval against the journal corpus; no LLM call required.

## Install

```bash
pip install sentence-transformers pytest
# then from the Week1_Scenario6 root:
pip install -e .          # optional: makes the package importable everywhere
```

On first run the model (~80 MB) is downloaded from HuggingFace and cached locally. Subsequent calls use the cache.

## Run tests

```bash
# from Week1_Scenario6/
pytest tests/test_scorer.py -v
```

All 7 acceptance tests (S1–S7 from prompt.md §6) must pass green.
