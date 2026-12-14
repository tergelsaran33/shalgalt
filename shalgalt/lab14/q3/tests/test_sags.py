import pytest
from delguur import Baraa, Sags
from delguur.sags import hongololt_huvi


@pytest.fixture
def sags():
    s = Sags()
    s.nemeh(Baraa("Талх", 2500))
    s.nemeh(Baraa("Сүү", 3000))
    return s


def test_too(sags):
    assert len(sags) == 2


def test_niit(sags):
    assert sags.niit() == 5500


def test_nemeh(sags):
    sags.nemeh(Baraa("Алим", 4000))
    assert len(sags) == 3
    assert sags.niit() == 9500


def test_buruu_zuil(sags):
    with pytest.raises(TypeError, match="Baraa"):
        sags.nemeh("Чихэр")


@pytest.mark.parametrize("dun, huvi", [
    (9999, 0),
    (10000, 5),
    (49999, 5),
    (50000, 15),
])
def test_hongololt(dun, huvi):
    assert hongololt_huvi(dun) == huvi
