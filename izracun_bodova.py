def izracunaj_bodove(natjecatelji):
  
    zavrsili = []

    for natjecatelj in natjecatelji:
        if natjecatelj["status"] == "zavrsio":
            zavrsili.append(natjecatelj)
  
    if len(zavrsili) == 0:
        for natjecatelj in natjecatelji:
            natjecatelj["bodovi"] = None
            natjecatelj["plasman"] = None

        return natjecatelji

  
    najbolje_vrijeme = min(
        natjecatelj["vrijeme"]
        for natjecatelj in zavrsili
    )

      zavrsili.sort(key=lambda n: n["vrijeme"])

  
    for i, natjecatelj in enumerate(zavrsili):
        vrijeme = natjecatelj["vrijeme"]

        bodovi = najbolje_vrijeme / vrijeme * 100

        natjecatelj["bodovi"] = round(bodovi, 2)
        natjecatelj["plasman"] = i + 1

  
    for natjecatelj in natjecatelji:
        if natjecatelj["status"] != "zavrsio":
            natjecatelj["bodovi"] = None
            natjecatelj["plasman"] = None

    return natjecatelji
