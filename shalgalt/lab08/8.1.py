# Бодлого 1. Цэнэглэдэг төхөөрөмж (interface)
from abc import ABC, abstractmethod


class Tsenegledeg(ABC):
    @abstractmethod
    def tsenegleh(self, minut):
        pass

    @abstractmethod
    def tseneg(self):
        pass


class Utas(Tsenegledeg):
    def __init__(self, ner, huvi):
        self.ner = ner
        self.huvi = huvi

    def tsenegleh(self, minut):
        self.huvi = min(100, self.huvi + minut * 2)   # 100-аас хэтрэхгүй

    def tseneg(self):
        return f"{self.ner}: {self.huvi}%"


class Zuuvan(Tsenegledeg):
    def __init__(self, ner, huvi):
        self.ner = ner
        self.huvi = huvi

    def tsenegleh(self, minut):
        self.huvi = min(100, self.huvi + minut * 1)

    def tseneg(self):
        return f"{self.ner}: {self.huvi}%"


def bugdiig_tsenegleh(tonoglol, minut):
    for t in tonoglol:
        t.tsenegleh(minut)
    print(f"--- {minut} минут цэнэглэв ---")
    for t in tonoglol:
        print(t.tseneg())


jagsaalt = [Utas("Утас", 20), Zuuvan("Зөөврийн компьютер", 40)]
bugdiig_tsenegleh(jagsaalt, 30)
bugdiig_tsenegleh(jagsaalt, 30)
