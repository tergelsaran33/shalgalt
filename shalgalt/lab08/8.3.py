# Бодлого 3. Хөнгөлөлттэй касс
from abc import ABC, abstractmethod


class Hongololt(ABC):
    @abstractmethod
    def hongolokh(self, dun):
        pass

    @abstractmethod
    def tailbar(self):
        pass


class HongololtGui(Hongololt):
    def hongolokh(self, dun):
        return dun

    def tailbar(self):
        return "Хөнгөлөлтгүй"


class HuviinHongololt(Hongololt):
    def __init__(self, huvi):
        self.huvi = huvi

    def hongolokh(self, dun):
        return dun - dun * self.huvi // 100

    def tailbar(self):
        return f"{self.huvi}% хөнгөлөлт"


class TogtmolHongololt(Hongololt):
    def __init__(self, hemjee):
        self.hemjee = hemjee

    def hongolokh(self, dun):
        return max(0, dun - self.hemjee)    # 0-ээс доош орохгүй

    def tailbar(self):
        return f"{self.hemjee}₮ хөнгөлөлт"


class Kassa:
    def __init__(self, hongololt):
        self.hongololt = hongololt          # composition

    def tootsoh(self, dun):
        tulah = self.hongololt.hongolokh(dun)
        print(f"{dun}₮ | {self.hongololt.tailbar()} | Төлөх: {tulah}₮")


kassa = Kassa(HongololtGui())
kassa.tootsoh(10000)
kassa.hongololt = HuviinHongololt(20)       # хөнгөлөлтийг солино
kassa.tootsoh(10000)
kassa.hongololt = TogtmolHongololt(3000)
kassa.tootsoh(10000)
kassa.tootsoh(2000)
