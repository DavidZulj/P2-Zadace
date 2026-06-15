import re

ime = "David"
prezime = "Žulj"

pattern = fr"^{ime[0]}.*[0-5].*\s.*{prezime[0]}$"

s = input("Unesi string: ")

if re.match(pattern, s):
    print("Podudaranje")
else:
    print("Nema podudaranja")
