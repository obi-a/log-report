# log-report

Parse the Apache-style access log at `/app/access.log` into a JSON summary report at `/app/report.json` with three fields: `total_requests`, `unique_ips`, and `top_path`.

- **Environment:** single image from `environment/Dockerfile` (Python 3.13 slim, digest-pinned), with `access.log` copied to `/app/` and pinned pytest + pytest-json-ctrf baked in. No solution or tests in the image.
- **Solution:** `solution/solve.sh` calls `solution/solve.py`, which computes the report from the log.
- **Verification:** `tests/test.sh` runs pytest with CTRF output and writes `1`/`0` to `/logs/verifier/reward.txt`. `tests/test_outputs.py` recomputes the reference summary from `/app/access.log` at verify time, asserts the report's keys and values, and checks the input log is unmodified (sha256).

Calibration: `harbor run -p . --agent oracle` scores reward 1.0; `harbor run -p . --agent nop` scores reward 0.
