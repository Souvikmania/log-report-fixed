# Access Log Report

There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

## Output format

`/app/report.json` must contain a single JSON object with exactly these three
keys:

1. `total_requests` (integer) — the total number of non-empty lines in the log.
2. `unique_ips` (integer) — the number of distinct client IP addresses (the
   first whitespace-separated field of each log line).
3. `top_path` (string) — the request path (e.g. `/index.html`) that appears in
   the most requests. If there is a tie, any one of the tied paths is
   acceptable.

## Success criteria

Your solution is graded on whether `/app/report.json`:

1. Exists and contains valid JSON.
2. Is a JSON object containing the keys `total_requests`, `unique_ips`, and
   `top_path`.
3. Has correct values for those three keys, computed from the actual contents
   of `/app/access.log`.
