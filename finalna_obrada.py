def grupiraj_po_natjecateljima(natjecatelji):
    grupirani = {}
    for natjecatelj in natjecatelji:
        ime = natjecatelj["ime"]
        if ime not in grupirani:
            grupirani[ime] = []
        grupirani[ime].append(natjecatelj)
    return grupirani


def grupiraj_po_kategorijama(natjecatelji):
    kategorije = {}
    for natjecatelj in natjecatelji:
        kategorija = natjecatelj["kategorija"]
        if kategorija not in kategorije:
            kategorije[kategorija] = []
        kategorije[kategorija].append(natjecatelj)
    return kategorije


def izdvoji_kategoriju(natjecatelji, kategorija):
    izdvojeni = []
    for natjecatelj in natjecatelji:
        if natjecatelj["kategorija"] == kategorija:
            izdvojeni.append(natjecatelj)
    return izdvojeni


def izracunaj_ukupne_bodove(bodovi, broj_natjecanja):
    k = broj_natjecanja // 2 + 1
    vazeci_bodovi = []
    for bod in bodovi:
        if bod is not None:
            vazeci_bodovi.append(bod)
    najbolji = sorted(vazeci_bodovi, reverse=True)[:k]
    return round(sum(najbolji), 2)



def obradi_natjecatelje(natjecatelji):
    grupirani = grupiraj_po_natjecateljima(natjecatelji)
    obradeni = []
    for ime, rezultati in grupirani.items():
        bodovi = []
        for rezultat in rezultati:
            bodovi.append(rezultat["bodovi"])
        ukupno = izracunaj_ukupne_bodove(
            bodovi, len(rezultati)
        )
        natjecatelj = {
            "ime": ime,
            "kategorija": rezultati[0]["kategorija"],
            "ukupno": ukupno
        }
        obradeni.append(natjecatelj)
    return obradeni



def sortiraj_natjecatelje(natjecatelji):
   def po_bodovima(natjecatelj):
       return natjecatelj["ukupno"]
   natjecatelji.sort(key=po_bodovima, reverse=True)
   return natjecatelji 



def izradi_poredak(natjecatelji):
    kategorije = grupiraj_po_kategorijama(natjecatelji)
    poredci = {}
    for kategorija, lista in kategorije.items():
        poredci[kategorija] = sortiraj_natjecatelje(lista)
    return poredci
  
