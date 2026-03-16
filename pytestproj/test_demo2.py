import pytest

def test_prog(setup):
    print("Hello")

@pytest.mark.smoke
@pytest.mark.skip
def test_add():
    a=4
    assert a+2 == 6, "Assertion failed"

@pytest.mark.smoke
def test_str():
    a="Hi"
    assert a == "Hii", "Assertion failed"


@pytest.mark.skip
def test_string():
    s = "Hello"
    assert s == "Helloo", "Assertion failed string not matched"


@pytest.mark.xfail  #Using xfail will run the Test case but will not print anything in report
def test_sub():
    b = 5
    assert b-2 == 4, "Assertion failed subtraction not matching"


def test_crossBrowser(crossBrowser):
    print(crossBrowser)
