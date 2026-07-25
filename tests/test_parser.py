from parser import analyze_website
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))


def test_python_org():
    result = analyze_website("https://www.python.org")

    assert result["status"] == 200
    assert "Python" in result["title"]


def test_invalid_url():
    result = analyze_website("abcd123")

    assert "error" in result
