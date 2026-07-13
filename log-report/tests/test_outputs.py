import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_criterion_1_report_created():
    """Success criterion 1: Create `/app/report.json`."""
    assert REPORT_PATH.exists(), "no report.json found"


def test_criterion_2_required_keys():
    """Success criterion 2: Include exactly `total_requests`, `unique_ips`, `top_path`."""
    data = load_report()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_criterion_3_total_requests():
    """Success criterion 3: `total_requests` is the number of non-empty log lines."""
    data = load_report()
    assert data["total_requests"] == 6


def test_criterion_4_unique_ips():
    """Success criterion 4: `unique_ips` is the number of distinct client IP addresses."""
    data = load_report()
    assert data["unique_ips"] == 3


def test_criterion_5_top_path():
    """Success criterion 5: `top_path` is the most frequently requested URL path."""
    data = load_report()
    assert data["top_path"] == "/index.html"
