# import-ийн 3 өөр хэлбэр
import durs                               # 1) бүхлээр нь: durs.функц()
from durs import kvadratyn_talbai         # 2) нэг функцийг нэрээр нь
import durs as d                          # 3) богино нэр өгөх

print("Тойрог r=3:", durs.toirgiin_talbai(3))
print("Квадрат 4:", kvadratyn_talbai(4))
print("Гипотенуз 3, 4:", d.gipotenuz(3, 4))
