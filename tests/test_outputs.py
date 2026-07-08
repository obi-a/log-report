import hashlib
import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")

# sha256 of the access.log baked into the image; guards against the agent
# rewriting the input so a fabricated report would "match".
LOG_SHA256 = "e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e"


def _reference():
    """Recompute the expected summary from the input log at verify time."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_input_log_unmodified():
    """/app/access.log is unchanged (criterion 5)."""
    assert LOG.exists(), "/app/access.log is missing"
    digest = hashlib.sha256(LOG.read_bytes()).hexdigest()
    assert digest == LOG_SHA256, "/app/access.log was modified"


def test_report_is_valid_json_object():
    """/app/report.json exists and parses as a JSON object (criterion 1)."""
    assert REPORT.exists(), "no /app/report.json found"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_report_has_exact_keys():
    """The report has exactly the three required keys (criterion 1)."""
    data = json.loads(REPORT.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_correct():
    """total_requests equals the number of non-empty log lines (criterion 2)."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == _reference()["total_requests"]


def test_unique_ips_correct():
    """unique_ips equals the number of distinct client IPs (criterion 3)."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == _reference()["unique_ips"]


def test_top_path_correct():
    """top_path is the most frequently requested path (criterion 4)."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == _reference()["top_path"]
