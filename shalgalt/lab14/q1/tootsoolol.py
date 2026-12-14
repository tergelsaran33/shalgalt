def nemeh(a, b):
    return a + b


def huvaah(a, b):
    if b == 0:
        raise ZeroDivisionError("0-д хуваах боломжгүй")
    return a / b


def dundaj(toonuud):
    return sum(toonuud) / len(toonuud)
