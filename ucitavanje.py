with open('Ulaz.txt', 'r', encoding='utf-8') as fajl:
    sadrzaj = fajl.read()                                 #ovaj dio uzima podatke iz Ulaz.txt i pretvara ga u string varijablu sadrzaj

redovi = sadrzaj.splitlines()

for red in redovi:
  red = red.strip()
  print(red)
    
