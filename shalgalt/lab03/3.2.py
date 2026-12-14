# Бодлого 2. Дэлгүүрийн бараа
class Baraa:
    def __init__(self, ner, une, too):
        self.ner = ner
        self.__une = une
        self.__too = too

    @property
    def une(self):
        return self.__une

    @une.setter
    def une(self, shine):
        if shine > 0:
            self.__une = shine
        else:
            print("Үнэ 0-ээс их байх ёстой!")

    @property
    def too(self):
        return self.__too

    @too.setter
    def too(self, shine):
        if shine >= 0:
            self.__too = shine
        else:
            print("Тоо сөрөг байж болохгүй!")


b = Baraa("Талх", 2500, 10)
print(b.ner, b.une, b.too)
b.une = 0
b.too = -3
print(b.ner, b.une, b.too)
b.une = 2800
b.too = 7
print(b.ner, b.une, b.too)
