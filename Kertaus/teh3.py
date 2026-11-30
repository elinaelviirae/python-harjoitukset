def analysoi_tuotanto(lista):
    summa = 0
    for maara in lista:
        summa += maara
    return summa

tuotanto = [120, 150, 90, 180, 160]
yhteensa = analysoi_tuotanto(tuotanto)

print("Tuotantomäärät:", tuotanto)
print("Tuotanto yhteensä:", yhteensa, "kpl")
print("Keskimääräinen päivätuotanto:", yhteensa / 5, "kpl")