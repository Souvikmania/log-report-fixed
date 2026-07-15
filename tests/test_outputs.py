import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

# Deliberately written independently of solution/solve.py so the test is
# validating the real outcome (correct stats), not just mirroring the
# reference implementation.
_LINE_RE = re.compile(r'^(\S+) \S+ \S+ \[[^\]]+\] "(\S+) (\S+) \S+" \d+ \S+')


def _expected_report():
    total = 0
    ips = set()
    paths = Counter()
    for raw_line in LOG_PATH.read_text().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        total += 1
        m = _LINE_RE.match(line)
        assert m, f"access.log line did not match expected format: {line!r}"
        ip, _method, path = m.group(1), m.group(2), m.group(3)
        ips.add(ip)
        paths[path] += 1
    top_path, _count = paths.most_common(1)[0]
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


def _load_report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    text = REPORT_PATH.read_text()
    assert text.strip(), "/app/report.json is empty"
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise AssertionError(f"/app/report.json is not valid JSON: {exc}")
    assert isinstance(data, dict), "/app/report.json must contain a JSON object"
    return data


def test_report_exists_and_is_valid_json_object():
    """instruction.md success criterion 1:
    /app/report.json exists and contains valid JSON."""
    _load_report()


def test_report_has_required_keys():
    """instruction.md success criterion 2:
    the JSON object contains total_requests, unique_ips, and top_path."""
    data = _load_report()
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"/app/report.json missing required key: {key!r}"


def test_report_values_are_correct():
    """instruction.md success criterion 3:
    total_requests, unique_ips, and top_path are correct for /app/access.log.
    A fabricated or no-op report must fail this test."""
    data = _load_report()
    expected = _expected_report()

    assert data.get("total_requests") == expected["total_requests"], (
        f"total_requests={data.get('total_requests')!r}, "
        f"expected {expected['total_requests']!r}"
    )
    assert data.get("unique_ips") == expected["unique_ips"], (
        f"unique_ips={data.get('unique_ips')!r}, "
        f"expected {expected['unique_ips']!r}"
    )
    assert data.get("top_path") == expected["top_path"], (
        f"top_path={data.get('top_path')!r}, expected {expected['top_path']!r}"
    )
