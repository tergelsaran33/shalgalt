# Бодлого 2. Дүнгийн CSV
import csv


class Oyutan:
    def __init__(self, ner, onoo):
        self.ner = ner
        self.onoo = onoo


oyutnuud = [Oyutan("Бат", 78), Oyutan("Сараа", 92),
            Oyutan("Тэмүүлэн", 85), Oyutan("Номин", 65)]

# CSV файлд бичих
with open("dun.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["ner", "onoo"])           # гарчиг
    for o in oyutnuud:
        w.writerow([o.ner, o.onoo])
print("dun.csv файлд хадгаллаа")

# CSV-ээс унших
unshsan = []
with open("dun.csv", "r", encoding="utf-8") as f:
    for mur in csv.DictReader(f):
        unshsan.append(Oyutan(mur["ner"], int(mur["onoo"])))   # текстийг тоо болгоно

niit = 0
for o in unshsan:
    niit += o.onoo
print(f"Нийт {len(unshsan)} оюутан, дундаж: {niit / len(unshsan)}")
print("80 ба түүнээс дээш оноотой:")
for o in unshsan:
    if o.onoo >= 80:
        print(f"  {o.ner}: {o.onoo}")
