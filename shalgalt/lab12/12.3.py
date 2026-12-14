# Бодлого 3. Агуулахын JSON
import json


class Baraa:
    def __init__(self, ner, une, too):
        self.ner = ner
        self.une = une
        self.too = too

    def __str__(self):
        return f"{self.ner}: {self.une}₮ x {self.too}"

    def to_dict(self):                    # объект -> dict
        return {"ner": self.ner, "une": self.une, "too": self.too}

    @classmethod
    def from_dict(cls, d):                # dict -> объект
        return cls(d["ner"], d["une"], d["too"])


class Aguulah:
    def __init__(self):
        self.baraanuud = []

    def nemeh(self, baraa):
        self.baraanuud.append(baraa)

    def hevleh(self):
        print(f"Агуулах: {len(self.baraanuud)} бараа")
        for b in self.baraanuud:
            print(f"  {b}")

    def hadgalah(self, file):
        jagsaalt = [b.to_dict() for b in self.baraanuud]
        with open(file, "w", encoding="utf-8") as f:
            json.dump(jagsaalt, f, ensure_ascii=False, indent=2)
        print(f"{len(jagsaalt)} бараа {file}-д хадгалагдлаа")

    @classmethod
    def achaalah(cls, file):
        aguulah = cls()
        try:
            with open(file, "r", encoding="utf-8") as f:
                jagsaalt = json.load(f)
        except FileNotFoundError:
            print(f"{file} олдсонгүй. Хоосон агуулах үүсгэлээ.")
            return aguulah
        except json.JSONDecodeError:
            print(f"{file} эвдэрсэн байна. Хоосон агуулах үүсгэлээ.")
            return aguulah
        for d in jagsaalt:
            aguulah.nemeh(Baraa.from_dict(d))
        return aguulah


a = Aguulah()
a.nemeh(Baraa("Гурил", 3500, 20))
a.nemeh(Baraa("Мах", 18000, 5))
a.nemeh(Baraa("Сонгино", 2000, 10))
a.hadgalah("aguulah.json")

Aguulah.achaalah("aguulah.json").hevleh()
Aguulah.achaalah("baihgui.json").hevleh()

with open("evderhii.json", "w", encoding="utf-8") as f:
    f.write("{ ner: Гурил")              # зориуд эвдэрхий бичнэ
Aguulah.achaalah("evderhii.json").hevleh()
