from unittest.mock import Mock
from src.reporter import Reporter


def test_generate_report() -> None:
    dead_code = {'line1', 'line2'}
    memory_leaks = {'line3', 'line4'}
    reporter = Reporter(dead_code, memory_leaks)
    report = reporter.generate_report()
    expected_report = 'Dead Code:
-----------------

line1
line2

Memory Leaks:
-----------------

line3
line4'
    assert report == expected_report