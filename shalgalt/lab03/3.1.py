# Бодлого 1. Нууц үг
class Hereglegch:
    def __init__(self, ner, nuuts_ug):
        self.ner = ner
        self.__nuuts_ug = nuuts_ug      # хоёр доогуур зураас = гаднаас харагдахгүй

    def nevtreh(self, ug):
        if ug == self.__nuuts_ug:
            print(f"{self.ner}: Амжилттай нэвтэрлээ")
        else:
            print(f"{self.ner}: Нууц үг буруу байна")

    def nuuts_ug_solih(self, huuchin, shine):
        if huuchin == self.__nuuts_ug:  # хуучин нь зөв бол л солино
            self.__nuuts_ug = shine
            print("Нууц үг солигдлоо")
        else:
            print("Хуучин нууц үг буруу тул солих боломжгүй")


bat = Hereglegch("Бат", "1234")
bat.nevtreh("1111")
bat.nevtreh("1234")
bat.nuuts_ug_solih("0000", "abcd")
bat.nuuts_ug_solih("1234", "abcd")
bat.nevtreh("abcd")
