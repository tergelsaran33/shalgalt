# Бодлого 3. Захиалгын төлөв
from enum import Enum


class Tolov(Enum):
    HULEEGDEJ_BUI = 1
    BELTGEJ_BUI = 2
    BELEN = 3


class Zahialga:
    dugaar_tooluur = 100         # классын хувьсагч

    def __init__(self, hool):
        Zahialga.dugaar_tooluur += 1
        self.dugaar = Zahialga.dugaar_tooluur   # 101, 102, ...
        self.hool = hool
        self.__tolov = Tolov.HULEEGDEJ_BUI      # нууц төлөв

    @property
    def tolov(self):             # зөвхөн унших
        return self.__tolov

    def daraagiin_shat(self):
        if self.__tolov == Tolov.BELEN:
            print(f"#{self.dugaar} аль хэдийн бэлэн болсон")
        else:
            self.__tolov = Tolov(self.__tolov.value + 1)
            print(f"#{self.dugaar} {self.hool}: {self.__tolov.name}")


z1 = Zahialga("Бууз")
z2 = Zahialga("Хуушуур")
print(z1.dugaar, z1.tolov.name)
print(z2.dugaar, z2.tolov.name)
z1.daraagiin_shat()
z1.daraagiin_shat()
z1.daraagiin_shat()
z2.daraagiin_shat()
