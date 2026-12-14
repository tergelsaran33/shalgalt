import pytest
from hadgalamj import Hadgalamj


@pytest.fixture
def dans():
    # тест бүрд шинэ хадгаламж өгнө
    return Hadgalamj("Бат", 10000)


def test_ehnii_uldegdel(dans):
    assert dans.uldegdel == 10000


def test_hiih(dans):
    dans.hiih(5000)
    assert dans.uldegdel == 15000


def test_avah(dans):
    dans.avah(3000)
    assert dans.uldegdel == 7000


def test_ih_avah(dans):
    with pytest.raises(ValueError, match="хүрэлцэхгүй"):
        dans.avah(20000)
    assert dans.uldegdel == 10000       # өөрчлөгдөөгүй


def test_sorog_hiih(dans):
    with pytest.raises(ValueError, match="эерэг"):
        dans.hiih(-100)
