def laske_voitto(kustannus, hinta, maara):
    return (hinta - kustannus) * maara

kustannus = float(input("Anna tuotteen valmistuskustannus (€): "))
hinta = float(input("Anna tuotteen myyntihinta (€): "))
maara = int(input("Kuinka monta tuotetta myytiin? "))

voitto = laske_voitto(kustannus, hinta, maara)
print("Kokonaisvoitto:", voitto, "€")

if voitto < 0:
    print("Tuotanto on tappiollista!")
else:
    print("Tuotanto on kannattavaa!")