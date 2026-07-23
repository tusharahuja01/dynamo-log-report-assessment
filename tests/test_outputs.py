import json
import os
import stat
from pathlib import Path

REPORT = Path("/app/report.json")


def _load_report():
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(REPORT, flags)
    try:
        mode = os.fstat(fd).st_mode
        assert stat.S_ISREG(mode), "/app/report.json must be a regular file"
        with os.fdopen(fd, encoding="utf-8", closefd=False) as handle:
            return json.load(handle)
    finally:
        os.close(fd)


def test_report_artifact_and_schema():
    """Criterion 1: report.json is a real JSON object with exactly the required keys."""
    assert not REPORT.is_symlink(), "/app/report.json must not be a symlink"
    assert REPORT.resolve().parent == Path("/app"), "report must resolve inside /app"
    report = _load_report()
    assert isinstance(report, dict)
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Criterion 2: total_requests is the exact non-empty-record count as an integer."""
    report = _load_report()
    assert type(report["total_requests"]) is int
    assert report["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips is the exact distinct-client count as an integer."""
    report = _load_report()
    assert type(report["unique_ips"]) is int
    assert report["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path is the exact most frequently requested path."""
    report = _load_report()
    assert type(report["top_path"]) is str
    assert report["top_path"] == "/index.html"
