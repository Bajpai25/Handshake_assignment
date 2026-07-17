# Log report

There is an Apache-style access log at `/app/access.log`.

Analyze it and write a JSON summary report to `/app/report.json`.

## Definitions

- A **request** is any non-empty line in the log.
- The **client IP** is the first whitespace-delimited field of a line.
- The **request path** is the second token inside the quoted request line,
  e.g. `/index.html` in `"GET /index.html HTTP/1.1"`.

## Success criteria

Your solution is correct if and only if all of the following hold:

1. `/app/report.json` exists and contains a single valid JSON object.
2. Its key `total_requests` is an integer equal to the total number of
   requests (non-empty lines) in `/app/access.log`.
3. Its key `unique_ips` is an integer equal to the number of distinct
   client IP addresses in the log.
4. Its key `top_path` is a string equal to the request path that occurs
   most often in the log.
5. The object contains exactly these three keys and no others.

Example output shape:

```json
{"total_requests": 123, "unique_ips": 45, "top_path": "/index.html"}
```
