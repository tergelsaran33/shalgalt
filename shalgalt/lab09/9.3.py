# Бодлого 3. Ангийн дүнгийн жагсаалт
class Oyutan:
    def __init__(self, kod, ner, onoo):
        self.kod = kod
        self.ner = ner
        self.__onoo = 0
        self.onoo = onoo

    @property
    def onoo(self):
        return self.__onoo

    @onoo.setter
    def onoo(self, shine):
        if 0 <= shine <= 100:
            self.__onoo = shine
        else:
            print(f"{self.ner}: {shine} оноо буруу!")   # 0 хэвээр үлдэнэ

    def __str__(self):
        return f"{self.kod} {self.ner}: {self.onoo}"

    def __eq__(self, busad):
        return self.kod == busad.kod

    def __lt__(self, busad):
        return self.onoo < busad.onoo


class Angi:
    def __init__(self, ner):
        self.ner = ner
        self.oyutnuud = []

    def nemeh(self, oyutan):
        if oyutan in self.oyutnuud:          # in нь __eq__-г ашиглана
            print(f"{oyutan.kod} кодтой оюутан аль хэдийн бүртгэлтэй!")
        else:
            self.oyutnuud.append(oyutan)

    def jagsaalt(self):
        print(f"--- {self.ner}: дүнгийн жагсаалт ---")
        erembelsen = sorted(self.oyutnuud, reverse=True)   # өндрөөс нь
        for i, o in enumerate(erembelsen, 1):
            print(f"{i}. {o}")


angi = Angi("IT 1-4")
angi.nemeh(Oyutan("B001", "Бат", 78))
angi.nemeh(Oyutan("B002", "Сараа", 92))
angi.nemeh(Oyutan("B003", "Тэмүүлэн", 85))
angi.nemeh(Oyutan("B002", "Сараа", 92))
angi.nemeh(Oyutan("B004", "Номин", 120))
angi.jagsaalt()
