# Бодлого 2. Цаг
class Tsag:
    def __init__(self, tsag, minut):
        self.tsag = tsag
        self.minut = minut

    def niit_minut(self):
        return self.tsag * 60 + self.minut

    def __str__(self):
        return f"{self.tsag:02d}:{self.minut:02d}"

    def __eq__(self, busad):
        return self.niit_minut() == busad.niit_minut()

    def __lt__(self, busad):
        return self.niit_minut() < busad.niit_minut()


t1 = Tsag(9, 5)
t2 = Tsag(10, 35)
t3 = Tsag(9, 5)
print(t1, t2, t3)
print(t1 == t3)
print(t1 == t2, t1 != t2)
print(t1 < t2)
jagsaalt = [Tsag(14, 0), Tsag(8, 30), Tsag(11, 45)]
for t in sorted(jagsaalt):      # sorted нь __lt__-г ашиглана
    print(t)
