The file /app/access.log contains an Apache-style access log. Parse it and write a JSON summary report to /app/report.json.

Success criteria:

1. /app/report.json exists and contains a single JSON object with exactly these three keys: "total_requests", "unique_ips", "top_path".
2. "total_requests" is an integer: the number of non-empty lines in /app/access.log.
3. "unique_ips" is an integer: the number of distinct client IP addresses (the first whitespace-separated field of each line).
4. "top_path" is a string: the request path (from the quoted request line, e.g. the "/index.html" in "GET /index.html HTTP/1.1") that appears most often in the log.
5. /app/access.log is not modified.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
