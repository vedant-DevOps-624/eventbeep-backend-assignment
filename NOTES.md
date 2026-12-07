# Notes
- **What broke:** `normalize_city()` missed capitalized aliases, `min_years()` took the highest number (`nums[-1]`), `dedupe()` was case-sensitive, and `fresher_feed()` deduped before fresher filtering (dropping 12 valid fresher posts).
- Fixed `normalize_city()` to lowercase keys before alias lookup and `min_years()` to take the lowest number in a range.
- Fixed `dedupe()` to match `(company, title, normalized_city)` case-insensitively according to the existing tests.
- Updated `fresher_feed()` so fresher filtering runs before deduplication.
- Added `search()` in `jobfeed/feed.py` with `city`, `role_contains`, and `fresher_only` filters plus newest-first (`posted_on`) sorting.
- Added FastAPI endpoints `/` and `/jobs` in `main.py` using the provided `data/jobs.json` dataset without a database.
- Added `requirements.txt` and `.gitignore`.
- **Threw away / omitted:** Avoided databases and extra dependencies; kept `tests/test_feed.py` and `data/jobs.json` unchanged.
