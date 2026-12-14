# Бодлого 2. Ажилтан ба менежер
class Ajiltan:
    def __init__(self, ner, tsalin):
        self.ner = ner
        self.tsalin = tsalin

    def orlogo(self):
        return self.tsalin

    def medeelel(self):
        print(f"{self.ner}: орлого {self.orlogo()}₮")


class Menejer(Ajiltan):
    def __init__(self, ner, tsalin, bagiin_too):
        super().__init__(ner, tsalin)     # нэр, цалинг эцэгт даалгана
        self.bagiin_too = bagiin_too

    def orlogo(self):                      # override: эцгийнхийг дахин бичнэ
        return super().orlogo() + self.bagiin_too * 50000

    def medeelel(self):                    # өргөтгөх: эцгийнхийг дуудаад нэмнэ
        super().medeelel()
        print(f"  Багийн гишүүд: {self.bagiin_too}")


Ajiltan("Бат", 1500000).medeelel()
Menejer("Сараа", 2000000, 4).medeelel()
