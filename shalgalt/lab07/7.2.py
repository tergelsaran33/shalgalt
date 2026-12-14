# Бодлого 2. Дүрсүүдийн талбай
from abc import ABC, abstractmethod


class Durs(ABC):
    def __init__(self, ner):
        self.ner = ner

    @abstractmethod
    def talbai(self):
        pass


class TegshUntsugt(Durs):
    def __init__(self, urt, urgun):
        super().__init__("Тэгш өнцөгт")
        self.urt = urt
        self.urgun = urgun

    def talbai(self):
        return self.urt * self.urgun


class Kvadrat(Durs):
    def __init__(self, tal):
        super().__init__("Квадрат")
        self.tal = tal

    def talbai(self):
        return self.tal * self.tal


class Gurvaljin(Durs):
    def __init__(self, suuri, undur):
        super().__init__("Гурвалжин")
        self.suuri = suuri
        self.undur = undur

    def talbai(self):
        return self.suuri * self.undur / 2


def niit_talbai(dursuud):
    niit = 0
    for d in dursuud:
        print(f"{d.ner}: {d.talbai()}")
        niit += d.talbai()
    return niit


def hamgiin_tom(dursuud):
    tom = dursuud[0]
    for d in dursuud:
        if d.talbai() > tom.talbai():
            tom = d
    return tom


dursuud = [TegshUntsugt(5, 3), Kvadrat(4), Gurvaljin(6, 7)]
print("Нийт талбай:", niit_talbai(dursuud))
print("Хамгийн том:", hamgiin_tom(dursuud).ner)
