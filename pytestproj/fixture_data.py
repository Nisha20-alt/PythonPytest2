import pytest

from pytestproj.conftest import dataLoad


@pytest.mark.usefixtures("dataLoad")
class Data:
    def test_data1(self, dataLoad):
        print(dataLoad)