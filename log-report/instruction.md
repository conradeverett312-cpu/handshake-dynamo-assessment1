An Apache-style access log is available at `/app/access.log`. Analyze the traffic and write a JSON summary report to `/app/report.json`.

1. Create `/app/report.json`.
2. Include exactly these keys: `total_requests`, `unique_ips`, `top_path`.
3. Set `total_requests` to the number of non-empty log lines in `/app/access.log`.
4. Set `unique_ips` to the number of distinct client IP addresses in the log.
5. Set `top_path` to the most frequently requested URL path in the log.
