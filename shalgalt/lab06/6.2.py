# Бодлого 2. Анги ба оюутнууд
class Oyutan:
    def __init__(self, ner, onoo):
        self.ner = ner
        self.onoo = onoo


class Angi:
    def __init__(self, ner):
        self.ner = ner
        self.oyutnuud = []               # хоосон жагсаалт

    def nemeh(self, oyutan):
        self.oyutnuud.append(oyutan)

    def dundaj(self):
        niit = 0
        for o in self.oyutnuud:
            niit += o.onoo
        return niit / len(self.oyutnuud)

    def shildeg(self):
        hamgiin = self.oyutnuud[0]
        for o in self.oyutnuud:
            if o.onoo > hamgiin.onoo:
                hamgiin = o
        return hamgiin

    def hevleh(self):
        print(f"{self.ner} анги, {len(self.oyutnuud)} оюутан:")
        for o in self.oyutnuud:
            print(f"  {o.ner}: {o.onoo}")
        print(f"Дундаж: {self.dundaj()}")
        print(f"Шилдэг: {self.shildeg().ner}")


a = Angi("IT 1-4")
a.nemeh(Oyutan("Бат", 78))
a.nemeh(Oyutan("Сараа", 92))
a.nemeh(Oyutan("Тэмүүлэн", 85))
a.nemeh(Oyutan("Номин", 65))
a.hevleh()
