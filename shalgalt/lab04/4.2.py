# Бодлого 2. Оюутны бүртгэл
class Oyutan:
    too = 0                      # классын хувьсагч: бүх оюутанд нийтийн

    def __init__(self, ner, nas):
        self.ner = ner
        self.nas = nas
        Oyutan.too += 1          # оюутан үүсэх бүрт 1-ээр нэмнэ

    @staticmethod
    def nasand_hursen(nas):      # self хэрэггүй
        return nas >= 18

    @classmethod
    def text_ees(cls, text):     # "Сараа,17" -> Oyutan
        ner, nas = text.split(",")
        return cls(ner, int(nas))

    @classmethod
    def niit(cls):
        print(f"Нийт оюутан: {cls.too}")


o1 = Oyutan("Бат", 18)
o2 = Oyutan.text_ees("Сараа,17")
o3 = Oyutan.text_ees("Тэмүүлэн,19")
for o in [o1, o2, o3]:
    print(o.ner, o.nas, Oyutan.nasand_hursen(o.nas))
Oyutan.niit()
