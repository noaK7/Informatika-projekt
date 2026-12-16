def izracunaj_bodove(natjecatelji):

    zavrsili = []

    for natjecatelj in natjecatelji:
        if natjecatelj["status"] == "zavrsio":
            zavrsili.append(natjecatelj)

    if len(zavrsili) == 0:
        for natjecatelj in natjecatelji:
            natjecatelj["bodovi"] = None

        return natjecatelji

    najbolje_vrijeme = min(
        natjecatelj["vrijeme"]
        for natjecatelj in zavrsili
    )

    for natjecatelj in natjecatelji:

        if natjecatelj["status"] == "zavrsio":

            vrijeme = natjecatelj["vrijeme"]

            bodovi = najbolje_vrijeme / vrijeme * 100

            natjecatelj["bodovi"] = round(bodovi, 2)

        else:
            natjecatelj["bodovi"] = None

    return natjecatelji


#Uctavanje podataka iz datoteke
with open("Ulaz.txt", "r", encoding="utf-8") as file:
    podaci = file.read()

natjecatelji = eval(podaci)


# Izracun bodova
natjecatelji = izracunaj_bodove(natjecatelji)


#saranje rjecnika
rezultati = []

for natjecatelj in natjecatelji:

    novi_natjecatelj = {
        "ime": natjecatelj["ime"],
        "kategorija": natjecatelj["kategorija"],
        "bodovi": natjecatelj["bodovi"],
        "natjecanje": natjecatelj["natjecanje"],
        "status": natjecatelj["status"]
    }

    rezultati.append(novi_natjecatelj)


# zpisivanje rezultat
with open("Rezultati.txt", "w", encoding="utf-8") as file:
    file.write(str(rezultati))
