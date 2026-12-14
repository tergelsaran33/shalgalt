# Бодлого 3. Оюутны дүн
class Oyutan:
    def __init__(self, ner, onoo):
        self.__ner = ner
        self.__onoo = 0        # эхний утга
        self.onoo = onoo       # setter-ээр дамжиж шалгагдана

    @property
    def ner(self):             # setter байхгүй = зөвхөн унших
        return self.__ner

    @property
    def onoo(self):
        return self.__onoo

    @onoo.setter
    def onoo(self, shine):
        if 0 <= shine <= 100:
            self.__onoo = shine
        else:
            print(f"{shine} буруу оноо. 0-100 хооронд байх ёстой!")

    @property
    def unelgee(self):         # хадгалахгүй, унших бүрд тооцоолно
        if self.__onoo >= 90:
            return "A"
        elif self.__onoo >= 80:
            return "B"
        elif self.__onoo >= 70:
            return "C"
        elif self.__onoo >= 60:
            return "D"
        else:
            return "F"


s = Oyutan("Сараа", 85)
print(s.ner, s.onoo, s.unelgee)
s.onoo = 120
print(s.ner, s.onoo, s.unelgee)
s.onoo = 95
print(s.ner, s.onoo, s.unelgee)
