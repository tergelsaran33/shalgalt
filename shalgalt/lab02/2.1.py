# Бодлого 1. Ном
class Nom:
    def __init__(self, ner, zohiogch, huudas):
        # Гаднаас ирсэн утгуудыг объектын дотор хадгална
        self.ner = ner
        self.zohiogch = zohiogch
        self.huudas = huudas

    def medeelel(self):
        print(f"{self.ner} - {self.zohiogch}, {self.huudas} хуудас")


n1 = Nom("Говийн үлгэр", "С.Сараа", 120)
n2 = Nom("Python эхлэл", "Б.Бат", 250)
n1.medeelel()
n2.medeelel()
