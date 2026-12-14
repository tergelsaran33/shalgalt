# Бодлого 1. Номын мэдээлэл
class Nom:
    def __init__(self, ner, zohiogch, on):
        self.ner = ner
        self.zohiogch = zohiogch
        self.on = on

    def __str__(self):        # print(nom) хийхэд ажиллана
        return f"\"{self.ner}\" - {self.zohiogch} ({self.on})"

    def __repr__(self):       # жагсаалт доторх хэлбэр
        return f"Nom('{self.ner}', '{self.zohiogch}', {self.on})"


n1 = Nom("Говийн үлгэр", "С.Сараа", 2019)
n2 = Nom("Python эхлэл", "Б.Бат", 2023)
print(n1)
print(n2)
print([n1, n2])
print("Шинэ ном: " + str(n2))
