"""Tests for Code Scanner"""

from codeguardian.scanner import CodeScanner


def test_scanner():
    scanner = CodeScanner()
    result = scanner.scan_code("print('hello')")
    assert result['status'] == 'clean'
