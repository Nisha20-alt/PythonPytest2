import pytest


@pytest.fixture(scope="class")
def setup():
    print("Run first")
    yield
    print("Execute at the last")


@pytest.fixture(scope="class")
def dataLoad():
    print("print data")
    return ["Nisha","Patil"]

@pytest.fixture(params=["chrome","Firefox","IE"])
def crossBrowser(request):
    return request.param







