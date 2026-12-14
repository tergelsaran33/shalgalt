# Бодлого 1. Дүрс
from abc import ABC, abstractmethod


class Durs(ABC):
    def __init__(self, ner):
        self.ner = ner

    @abstractmethod
    def talbai(self):          # хүү класс заавал бичнэ
        pass

    @abstractmethod
    def perimetr(self):
        pass

    def medeelel(self):
        print(f"{self.ner}: талбай {self.talbai()}, периметр {self.perimetr()}")


class TegshUntsugt(Durs):
    def __init__(self, urt, urgun):
        super().__init__("Тэгш өнцөгт")
        self.urt = urt
        self.urgun = urgun

    def talbai(self):
        return self.urt * self.urgun

    def perimetr(self):
        return 2 * (self.urt + self.urgun)


class Kvadrat(Durs):
    def __init__(self, tal):
        super().__init__("Квадрат")
        self.tal = tal

    def talbai(self):
        return self.tal * self.tal

    def perimetr(self):
        return 4 * self.tal


TegshUntsugt(5, 3).medeelel()
Kvadrat(4).medeelel()
