# Beep Job Feed Search

Python job feed cleaner and search API for fictional fresher job posts.

## Fix and tests

The feed fixes experience-range parsing, case-insensitive city aliases, and duplicate detection. Run:

```bash
pip install -r requirements.txt
pytest -q
```

## Search API

```bash
uvicorn app:app --reload
```

Then try `GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst` or open
`http://127.0.0.1:8000/docs`.

Query parameters:
- `city` (optional): city name or supported alias
- `q` (optional): case-insensitive substring in job title
- `fresher_only` (optional, default `true`): limit to fresher-eligible jobs

Results are JSON and sorted by `posted_on` newest first.
