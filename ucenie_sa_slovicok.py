fr = open('ucenie_sa_slovicok.txt', "r")
slov = []
anglicke = []

slova = fr.readlines()
fr.close()

for s in range(0, len(slova) - 1, 2):
    slov.append(slova[s].strip())
    anglicke.append(slova[s+1].strip())

mode = input("s/a: ")

if mode == "s":
    otazky = slov
    odpovede = anglicke
else:
    otazky = anglicke
    odpovede = slov

nesp = 0
while len(otazky) > 0:
    spravne = []
    for i in range(len(otazky)):
        print(otazky[i])
        odpoved = input().strip()
        if odpoved != odpovede[i]:
            print("nespravne")
            nesp += 1
        else:
            print("spravne")
            spravne.append(i)
    for i in reversed(spravne):
        otazky.pop(i)
        odpovede.pop(i)

print()
print(f"vyhral si - {nesp} nesprávne")