def kustannus(hinta, maara):
    return hinta * maara

hinta = float(input("Anna tuotteen valmistuskustannus (€): "))
maara = int(input("Kuinka monta tuotetta valmistetaan? "))
print("Valmistuksen kokonaiskustannus:", kustannus(hinta, maara), "€")