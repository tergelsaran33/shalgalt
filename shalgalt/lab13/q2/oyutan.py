class Oyutan:
    def __init__(self, ner, onoo):
        self.ner = ner
        self.onoo = onoo

    def unelgee(self):
        if self.onoo >= 90:
            return "A"
        elif self.onoo >= 80:
            return "B"
        elif self.onoo >= 70:
            return "C"
        elif self.onoo >= 60:
            return "D"
        else:
            return "F"

    def __str__(self):
        return f"{self.ner}: {self.onoo} ({self.unelgee()})"


# Энэ файлыг шууд ажиллуулсан үед л ажиллана. import хийхэд ажиллахгүй.
if __name__ == "__main__":
    print("--- oyutan.py шалгалт ---")
    print(Oyutan("Туршилт", 95))
    print(Oyutan("Туршилт", 50))
