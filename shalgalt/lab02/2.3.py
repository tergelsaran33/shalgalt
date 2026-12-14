# Бодлого 3. Хадгаламж
class Hadgalamj:
    def __init__(self, ezen, uldegdel=0):
        self.ezen = ezen
        self.uldegdel = uldegdel

    def medeelel(self):
        print(f"{self.ezen}: үлдэгдэл {self.uldegdel}₮")

    def hiih(self, dun):
        self.uldegdel = self.uldegdel + dun   # үлдэгдэл дээр нэмнэ
        self.medeelel()

    def avah(self, dun):
        if dun > self.uldegdel:               # авах дүн үлдэгдлээс их бол
            print("Үлдэгдэл хүрэлцэхгүй байна!")
        else:
            self.uldegdel = self.uldegdel - dun
        self.medeelel()                       # аль ч тохиолдолд хэвлэнэ


bat = Hadgalamj("Бат")
bat.medeelel()
bat.hiih(10000)
bat.avah(3000)
bat.avah(20000)
