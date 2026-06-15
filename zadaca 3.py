import random

studenti = [["Alice","25","USA"],
            ["Bob","30","Canada"],
            ["Eve","22","UK"]]

rezultati = {s[0]: random.randint(1,5) for s in studenti}
studenti_sortirani = sorted(rezultati.keys(), key=lambda x: x.split()[-1])

broj_ocjena = {}
for o in rezultati.values():
    broj_ocjena[o] = broj_ocjena.get(o,0) + 1

polozili = sum(1 for o in rezultati.values() if o > 1)
postotak = polozili / len(studenti) * 100

rangovi = {"Nedovoljan":0,"Dovoljan":0,"Dobar":0,"Vrlodobar":0,"Izvrstan":0}
if postotak < 50: rangovi["Nedovoljan"] += 1
elif postotak < 65: rangovi["Dovoljan"] += 1
elif postotak < 80: rangovi["Dobar"] += 1
elif postotak < 90: rangovi["Vrlodobar"] += 1
else: rangovi["Izvrstan"] += 1

for s in studenti_sortirani:
    print(s, rezultati[s])
print(broj_ocjena)
print(postotak,"%")
print(rangovi)
