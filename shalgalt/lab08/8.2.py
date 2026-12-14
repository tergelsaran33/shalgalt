# Бодлого 2. Спортын наадам (олон interface)
from abc import ABC, abstractmethod


class Guidag(ABC):
    @abstractmethod
    def guih(self):
        pass


class Usardag(ABC):
    @abstractmethod
    def usrah(self):
        pass


class Shiddeg(ABC):
    @abstractmethod
    def shideh(self):
        pass


# Нэг класс хэд хэдэн interface-ийг хамт хэрэгжүүлж болно
class Sagsanbombogchin(Guidag, Usardag, Shiddeg):
    def guih(self):
        print("Сагсан бөмбөгчин: талбайгаар гүйлээ")

    def usrah(self):
        print("Сагсан бөмбөгчин: сагс руу үсэрлээ")

    def shideh(self):
        print("Сагсан бөмбөгчин: бөмбөг шидлээ")


class Guigch(Guidag):
    def guih(self):
        print("Гүйгч: 100 метр гүйлээ")


class Tuulai(Guidag, Usardag):
    def guih(self):
        print("Туулай: хурдан гүйлээ")

    def usrah(self):
        print("Туулай: бут дээгүүр үсэрлээ")


def guih_tsag(orolsogchid):
    print("== Гүйх ==")
    for o in orolsogchid:
        if isinstance(o, Guidag):       # гүйх чадвартай эсэхийг шалгана
            o.guih()


def usrah_tsag(orolsogchid):
    print("== Үсрэх ==")
    for o in orolsogchid:
        if isinstance(o, Usardag):
            o.usrah()


def shideh_tsag(orolsogchid):
    print("== Шидэх ==")
    for o in orolsogchid:
        if isinstance(o, Shiddeg):
            o.shideh()


orolsogchid = [Sagsanbombogchin(), Guigch(), Tuulai()]
guih_tsag(orolsogchid)
usrah_tsag(orolsogchid)
shideh_tsag(orolsogchid)
