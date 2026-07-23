Analyze the Apache-style access log at `/app/access.log` and write a JSON report to
`/app/report.json`.

1. The output must be a regular file, not a symbolic link, containing a JSON object
   with exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must be an integer equal to the number of non-empty log records.
3. `unique_ips` must be an integer equal to the number of distinct client IP
   addresses in those records.
4. `top_path` must be the string request path that occurs most often. If multiple
   paths have the same highest count, use the path whose first occurrence appears
   earliest in the log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
