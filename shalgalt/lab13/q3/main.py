import random
from delguur import Baraa, Sags           # __init__.py-ийн ачаар богино import

sags = Sags()
sags.nemeh(Baraa("Талх", 2500))
sags.nemeh(Baraa("Сүү", 3000))
sags.nemeh(Baraa("Алим", 4000))
try:
    sags.nemeh("Чихэр")                   # Baraa биш тул алдаа гарна
except TypeError as e:
    print("Алдаа:", e)

for b in sags.baraanuud:
    print(b)
print(f"{len(sags)} бараа, нийт {sags.niit()}₮")

random.seed(3)                            # үр дүн үргэлж ижил байхын тулд
huvi = random.choice([5, 10, 15, 20])
print(f"Азын хөнгөлөлт: {huvi}%")
print(f"Төлөх: {int(sags.niit() * (100 - huvi) / 100)}₮")
