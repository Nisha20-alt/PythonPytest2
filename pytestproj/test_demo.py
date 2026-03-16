import pytest


def test_prog():
    msg = "Hi"
    assert msg == "Hi", "Test Failed"

@pytest.mark.smoke
def test_sub(setup):
    a = 5
    assert a-2 == 3, "Assertion failed"