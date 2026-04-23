def atvalt_perc(perc):
    ora = perc // 60
    maradek_perc = perc % 60
    return ora, maradek_perc


for i in range(3):
    cim = input("add meg egy film cimét: ")
    percek = int(input("hany perces a film: "))

    ora, perc = atvalt_perc(percek)

    print(f"A(z) {cim} című film {ora} óra {perc} perc hosszú.")