# Бодлого 3. MyString класс
class MyString:
    def __init__(self, text):
        self.text = text

    def __str__(self):
        return self.text

    def __len__(self):
        return len(self.text)

    def __add__(self, busad):
        return MyString(self.text + " " + busad.text)

    def __mul__(self, too):
        return MyString(self.text * too)

    def __getitem__(self, index):
        return self.text[index]

    def __contains__(self, ug):
        return ug in self.text

    def __eq__(self, busad):
        return self.text.lower() == busad.text.lower()   # том жижиг үсэг ялгахгүй

    def ugiin_too(self):
        return len(self.text.split())

    def urvuu(self):
        return MyString(self.text[::-1])


s = MyString("Python бол гоё")
print(s, "|", len(s), "тэмдэгт |", s.ugiin_too(), "үг")
print(s[0], s[-1])
print("гоё" in s, "муу" in s)
print(s + MyString("хэл"))
print(MyString("Ура! ") * 3)
print(MyString("PYTHON") == MyString("python"))
print(MyString("Буузны газар").urvuu())
