from .baraa import Baraa          # relative import: нэг package доторх файл


class Sags:
    def __init__(self):
        self.baraanuud = []

    def nemeh(self, baraa):
        if not isinstance(baraa, Baraa):
            raise TypeError("Зөвхөн Baraa нэмнэ")
        self.baraanuud.append(baraa)

    def __len__(self):
        return len(self.baraanuud)

    def niit(self):
        dun = 0
        for b in self.baraanuud:
            dun += b.une
        return dun


def hongololt_huvi(dun):
    if dun >= 50000:
        return 15
    if dun >= 10000:
        return 5
    return 0
