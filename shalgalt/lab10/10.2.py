# Бодлого 2. Худалдааны сагс
class Sags:
    def __init__(self, ezen):
        self.ezen = ezen
        self.baraanuud = []              # (ner, une) tuple-үүд

    def nemeh(self, ner, une):
        self.baraanuud.append((ner, une))

    def niit(self):
        dun = 0
        for ner, une in self.baraanuud:
            dun += une
        return dun

    def __len__(self):
        return len(self.baraanuud)

    def __getitem__(self, index):
        return self.baraanuud[index]

    def __contains__(self, ner):
        for b in self.baraanuud:
            if b[0] == ner:
                return True
        return False

    def __add__(self, busad):
        shine = Sags(f"{self.ezen} ба {busad.ezen}")
        shine.baraanuud = self.baraanuud + busad.baraanuud
        return shine

    def __str__(self):
        return f"{self.ezen}: {len(self)} бараа, {self.niit()}₮"


bat = Sags("Бат")
bat.nemeh("Талх", 2500)
bat.nemeh("Сүү", 3000)
saraa = Sags("Сараа")
saraa.nemeh("Алим", 4000)
print(bat)
print(saraa)
print(bat[0])
print("Сүү" in bat, "Алим" in bat)
hoyor = bat + saraa
print(hoyor)
for ner, une in hoyor:                  # __getitem__ ингэж for-д ажиллана
    print(f"- {ner}: {une}₮")
