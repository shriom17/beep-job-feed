# Notes
- Broken: experience parsing was unsafe for missing values, and duplicate URL comparison did not normalize query ordering or all requested URL components.
- Changed: safe minimum-experience parsing, case-insensitive city aliases and fields, URL canonicalization, safe filters, and newest-first sorting.
- Preserved: FastAPI `GET /jobs`, `data/jobs.json`, query mappings, JSON response, and `/docs`.
- Not implemented: project rewrite, external job feeds, new project dependencies, or unrelated features.
- Added focused regression tests in `tests/test_feed_requirements.py`; original tests remain unchanged.
- Tests: `python -m pytest -q` — 7 passed.
- Additional checks: `python -m compileall -q app.py jobfeed tests` passed; API route, query schema, default, and `/docs` verified.
- No hidden tests were run.
