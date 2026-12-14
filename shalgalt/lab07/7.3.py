# Бодлого 3. Хүргэлтийн үйлчилгээ (duck typing)
# Гурван класс хоорондоо холбоогүй, гэхдээ ижил нэртэй методтой.
class Yavgan:
    ner = "Явган"

    def une(self, km):
        return 1000 + km * 500

    def hugatsaa(self, km):
        return km * 15


class Mashin:
    ner = "Машин"

    def une(self, km):
        return 3000 + km * 300

    def hugatsaa(self, km):
        return 10 + km * 3


class Drone:
    ner = "Дрон"

    def une(self, km):
        return 5000

    def hugatsaa(self, km):
        return km * 2


def haritsuulah(hurgeltuud, km):
    print(f"--- {km} км хүргэлт ---")
    hamgiin_hyamd = hurgeltuud[0]
    for h in hurgeltuud:
        print(f"{h.ner}: {h.une(km)}₮, {h.hugatsaa(km)} минут")
        if h.une(km) < hamgiin_hyamd.une(km):   # зөвхөн хатуу бага бол солино
            hamgiin_hyamd = h
    print(f"Хамгийн хямд: {hamgiin_hyamd.ner}")


hurgeltuud = [Yavgan(), Mashin(), Drone()]
haritsuulah(hurgeltuud, 2)
haritsuulah(hurgeltuud, 10)
