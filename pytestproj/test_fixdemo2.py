import pytest

@pytest.mark.usefixtures("setup")
class TestDemo:
    def test_1st_demo(self):
        print("Demo1")

    def test_2nd_avs(self):
        print("Demo2")

    def test_3rd_demo(self):
        print("Demo3")

@pytest.mark.usefixtures("dataLoad")
class Data:
    def test_data(self, dataLoad):
        print(dataLoad)