import pytest
from tootsoolol import nemeh, huvaah, dundaj


def test_nemeh():
    assert nemeh(2, 3) == 5


def test_nemeh_sorog():
    assert nemeh(-4, 1) == -3


def test_huvaah():
    assert huvaah(10, 4) == 2.5


def test_dundaj():
    # бутархай тул approx ашиглана
    assert dundaj([0.1, 0.2, 0.3]) == pytest.approx(0.2)


def test_tegt_huvaah():
    with pytest.raises(ZeroDivisionError):
        huvaah(5, 0)
