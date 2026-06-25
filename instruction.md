An Apache-style access log is available at /app/access.log.

Read the log and create a JSON report at /app/report.json.

The JSON object must contain:

1. total_requests — total number of log entries.
2. unique_ips — number of unique client IP addresses.
3. top_path — request path appearing most frequently.

Success criteria:

1. Output is written to /app/report.json.
2. Output is valid JSON.
3. JSON contains exactly the required fields.
4. Values are computed from /app/access.log.