class Hadgalamj:
    def __init__(self, ezen, uldegdel=0):
        self.ezen = ezen
        self.uldegdel = uldegdel

    def hiih(self, dun):
        if dun <= 0:
            raise ValueError("Дүн эерэг байх ёстой")
        self.uldegdel = self.uldegdel + dun

    def avah(self, dun):
        if dun > self.uldegdel:
            raise ValueError("Үлдэгдэл хүрэлцэхгүй")
        self.uldegdel = self.uldegdel - dun
