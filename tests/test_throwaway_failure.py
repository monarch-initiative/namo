"""Throwaway: fails on purpose, to show what the Claude review does with a failing suite (#98). Never merge."""


def test_fails_on_purpose():
    assert False, "deliberate failure for the review-gate test in #98"
