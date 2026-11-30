hinnat = {"omena": 0.4, "banaani": 0.25, "appelsiini": 0.72}

hedelma = input("Anna hedelmän nimi: ")
if hedelma in hinnat:
    print("Hinta:", hinnat[hedelma], "€")
else:
    print("Hedelmää ei löydy.")