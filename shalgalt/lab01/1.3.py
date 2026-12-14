class Utas:
  def tsenegleh(self, huvi):
    self.tseneg = self.tseneg + huvi
    print(f"{self.ezen}-ийн утас: {huvi}% цэнэглэлээ. Одоо {self.tseneg}%")
u1 = Utas()
u1.ezen = "Бат"
u1.tseneg = 20
u2 = Utas()
u2.ezen = "Сараа"
u2.tseneg = 50
u1.tsenegleh(30)
u2.tsenegleh(10)
print(u1.tseneg, u2.tseneg)
