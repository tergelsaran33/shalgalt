# Бодлого 3. Тээврийн хэрэгсэл
class Teever:
    def __init__(self, ner, hurd):
        self.ner = ner
        self.__hurd = 0
        self.hurd = hurd          # setter-ээр шалгагдана

    @property
    def hurd(self):
        return self.__hurd

    @hurd.setter
    def hurd(self, shine):
        if 0 <= shine <= 200:
            self.__hurd = shine
        else:
            print(f"{self.ner}: {shine} км/ц хурд боломжгүй!")

    def medeelel(self):
        print(f"{self.ner}: {self.hurd} км/ц")


class Mashin(Teever):
    def __init__(self, ner, hurd, suudal):
        super().__init__(ner, hurd)
        self.suudal = suudal

    def medeelel(self):
        super().medeelel()
        print(f"  Суудал: {self.suudal}")


class Avtobus(Mashin):
    def __init__(self, ner, hurd, suudal, chiglel):
        super().__init__(ner, hurd, suudal)
        self.chiglel = chiglel

    def medeelel(self):
        super().medeelel()
        print(f"  Чиглэл: {self.chiglel}")


dugui = Teever("Дугуй", 25)
prius = Mashin("Приус", 90, 5)
avtobus = Avtobus("Автобус", 60, 40, "Сансар - Зайсан")
avtobus.hurd = 300                      # боломжгүй хурд
for t in [dugui, prius, avtobus]:
    t.medeelel()
print(isinstance(avtobus, Mashin), isinstance(prius, Avtobus))
