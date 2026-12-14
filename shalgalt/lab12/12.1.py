# Бодлого 1. Тэмдэглэлийн дэвтэр
class Temdeglel:
    def __init__(self, file):
        self.file = file

    def tseverleh(self):
        with open(self.file, "w", encoding="utf-8") as f:   # "w" = хоосолно
            pass

    def nemeh(self, text):
        with open(self.file, "a", encoding="utf-8") as f:   # "a" = ард нэмнэ
            f.write(text + "\n")

    def unshih(self):
        try:
            with open(self.file, "r", encoding="utf-8") as f:
                mur = f.readlines()
        except FileNotFoundError:
            print(f"{self.file}: файл олдсонгүй")
            return
        print(f"{self.file}: {len(mur)} тэмдэглэл")
        for i, m in enumerate(mur, 1):
            print(f"  {i}. {m.strip()}")


d = Temdeglel("temdeglel.txt")
d.tseverleh()
d.nemeh("Лаб 12-ыг уншсан")
d.nemeh("JSON-ийн жишээг ажиллуулсан")
d.nemeh("Бодлого 2-ыг маргааш хийнэ")
d.unshih()
Temdeglel("baihgui.txt").unshih()
