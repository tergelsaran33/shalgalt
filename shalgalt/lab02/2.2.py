# Бодлого 2. Кино тасалбар
class Tasalbar:
    def __init__(self, kino, une=8000, too=1):   # une, too нь анхдагч утгатай
        self.kino = kino
        self.une = une
        self.too = too

    def niit(self):
        # Нийт үнийг тооцоод буцаана (хэвлэхгүй)
        return self.une * self.too

    def hevleh(self):
        # niit() методыг self-ээр дуудаж ашиглана
        print(f"{self.kino}: {self.too} ширхэг, нийт {self.niit()}₮")


t1 = Tasalbar("Чингис хаан")        # үнэ, тоо нь анхдагчаараа
t2 = Tasalbar("Тэмүүжин", too=3)    # үнийг алгасаад too-г нэрээр нь өгнө
t3 = Tasalbar("Хүүхэлдэйн кино", 5000, 2)
t1.hevleh()
t2.hevleh()
t3.hevleh()
