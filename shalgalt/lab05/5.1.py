# Бодлого 1. Амьтад
class Amitan:
    def __init__(self, ner, nas):
        self.ner = ner
        self.nas = nas

    def medeelel(self):
        print(f"{self.ner}, {self.nas} настай")

    def idah(self):
        print(f"{self.ner} идэж байна")


class Nohoi(Amitan):          # Amitan-аас өвлөнө, __init__ бичихгүй
    def hutsah(self):
        print(f"{self.ner}: Ваф ваф!")


class Muur(Amitan):
    def miyaaglah(self):
        print(f"{self.ner}: Мяу!")


n = Nohoi("Хэсэг", 3)
m = Muur("Цагаахан", 2)
n.medeelel()
n.idah()
n.hutsah()
m.medeelel()
m.idah()
m.miyaaglah()
