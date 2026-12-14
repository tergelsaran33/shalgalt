# Бодлого 1. Амьтдын дуу
class Amitan:
    def __init__(self, ner):
        self.ner = ner

    def duu_garah(self):
        return "..."

    def medeelel(self):                  # зөвхөн эндээ нэг удаа бичнэ
        print(f"{self.ner}: {self.duu_garah()}")


class Nohoi(Amitan):
    def duu_garah(self):
        return "Ваф ваф!"


class Muur(Amitan):
    def duu_garah(self):
        return "Мяу!"


class Uher(Amitan):
    def duu_garah(self):
        return "Мөөө!"


class Honi(Amitan):
    def duu_garah(self):
        return "Мээ!"


amitnuud = [Nohoi("Хэсэг"), Muur("Цагаахан"), Uher("Бор"),
            Honi("Хурга"), Amitan("Загас")]
for a in amitnuud:
    a.medeelel()
