"""Verifier for dynamo/log-report.

One test per success criterion in instruction.md (criteria 1-5).
Ground truth is recomputed independently from /app/access.log, so the
verifier cannot be gamed by writing a file with plausible-looking values.
"""

import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")

REQUEST_RE = re.compile(r'"[A-Z]+ (\S+) ')


def expected_values():
    """Independently compute ground truth from the access log."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def load_report():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty log lines."""
    total, _, _ = expected_values()
    got = load_report().get("total_requests")
    assert got == total, f"total_requests: expected {total}, got {got!r}"


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs."""
    _, unique, _ = expected_values()
    got = load_report().get("unique_ips")
    assert got == unique, f"unique_ips: expected {unique}, got {got!r}"


def test_top_path():
    """Criterion 4: top_path equals the most frequent request path."""
    _, _, top = expected_values()
    got = load_report().get("top_path")
    assert got == top, f"top_path: expected {top!r}, got {got!r}"


def test_no_extra_keys():
    """Criterion 5: the object contains exactly the three required keys."""
    keys = set(load_report().keys())
    assert keys == {"total_requests", "unique_ips", "top_path"}, (
        f"expected exactly the three required keys, got {sorted(keys)}"
    )
