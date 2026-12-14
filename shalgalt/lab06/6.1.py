# Бодлого 1. Машин ба хөдөлгүүр (composition)
class Hodolguur:
    def __init__(self, huch):
        self.huch = huch

    def asaah(self):
        print(f"{self.huch} морины хүчтэй хөдөлгүүр асав. Тр-р-р!")


class Mashin:
    def __init__(self, ner, hodolguur):
        self.ner = ner
        self.hodolguur = hodolguur       # Hodolguur объектыг дотроо хадгална

    def yavah(self):
        print(f"{self.ner} хөдлөхөд бэлэн боллоо")
        self.hodolguur.asaah()           # ажлыг хөдөлгүүрт даалгана
        print(f"{self.ner} явлаа!")


h = Hodolguur(150)
m = Mashin("Приус", h)
m.yavah()
print(f"Хөдөлгүүрийн хүч: {m.hodolguur.huch}")
