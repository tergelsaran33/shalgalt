# Бодлого 1. Аюулгүй хуваагч
def tootsoh(a_text, b_text):
    try:
        a = float(a_text)
        b = float(b_text)
        hariu = a / b
    except ValueError:                  # тоо биш бол
        print(f"'{a_text}', '{b_text}': тоо биш утга байна")
    except ZeroDivisionError:           # 0-д хуваавал
        print(f"{a_text} / {b_text}: 0-д хуваах боломжгүй")
    else:                               # алдаа гараагүй бол
        print(f"{a_text} / {b_text} = {hariu}")
    finally:                            # ямар ч тохиолдолд
        print("Тооцоо дууслаа")


tootsoh("10", "4")
tootsoh("10", "0")
tootsoh("abc", "2")
