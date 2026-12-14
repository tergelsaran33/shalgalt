# Бодлого 2. Оюутны бүртгэл
class Oyutan:
    def __init__(self, ner, onoo):
        self.ner = ner
        self.__onoo = 0
        self.onoo = onoo                 # үүсэх үед ч шалгана

    @property
    def onoo(self):
        return self.__onoo

    @onoo.setter
    def onoo(self, shine):
        if not isinstance(shine, int):
            raise TypeError(f"Оноо бүхэл тоо байх ёстой: {shine}")
        if shine < 0 or shine > 100:
            raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {shine}")
        self.__onoo = shine


ogogdol = [("Бат", 78), ("Сараа", 120), ("Тэмүүлэн", "наян"), ("Номин", 95)]
burtgesen = []
for ner, onoo in ogogdol:
    try:
        burtgesen.append(Oyutan(ner, onoo))
    except (TypeError, ValueError) as e:
        print(f"{ner}: {type(e).__name__} - {e}")

print("Бүртгэгдсэн:")
for o in burtgesen:
    print(f"  {o.ner}: {o.onoo}")
