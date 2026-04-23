nevek = []
tomegek = []

for i in range(3):
    nev = input("add meg egy allatfaj nevet: ")
    tomeg = int(input("hany kilogramm a tömege egy peldanynak: "))
    
    nevek.append(nev)
    tomegek.append(tomeg)

for i in range(3):
    print("a", nevek[i], "tömege", tomegek[i], "kg.")

max_index = 0

for i in range(3):
    if tomegek[i] > tomegek[max_index]:
        max_index = i

with open("legnehezebb.txt", "w", encoding="utf-8") as f:
    f.write("a " + nevek[max_index] + " a legnehezebb.")