# Бодлого 3. Номын сан (удамшил + composition)
class Nom:
    def __init__(self, ner, zohiogch):
        self.ner = ner
        self.zohiogch = zohiogch

    def medeelel(self):
        return f"{self.ner} ({self.zohiogch})"


class ElektronNom(Nom):
    def __init__(self, ner, zohiogch, hemjee):
        super().__init__(ner, zohiogch)
        self.hemjee = hemjee

    def medeelel(self):
        return super().medeelel() + f" - {self.hemjee} MB"


class NomiinSan:
    def __init__(self, ner):
        self.ner = ner
        self.nomnuud = []

    def nemeh(self, nom):
        self.nomnuud.append(nom)

    def hevleh(self):
        print(f"{self.ner}: {len(self.nomnuud)} ном")
        for i, nom in enumerate(self.nomnuud, 1):   # 1-ээс дугаарлана
            print(f"  {i}. {nom.medeelel()}")

    def haih(self, ner):
        for nom in self.nomnuud:
            if nom.ner == ner:
                print(f"Олдлоо: {nom.medeelel()}")
                return nom
        print(f"'{ner}' ном олдсонгүй")
        return None


san = NomiinSan("Коллежийн номын сан")
san.nemeh(Nom("Говийн үлгэр", "С.Сараа"))
san.nemeh(ElektronNom("Python эхлэл", "Б.Бат", 12))
san.nemeh(Nom("Математик", "Д.Дорж"))
san.hevleh()
san.haih("Python эхлэл")
san.haih("Физик")
print(ElektronNom.__mro__)
