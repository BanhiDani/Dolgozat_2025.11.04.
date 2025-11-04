import random

""" 1. Feladat """

def elso_feladat():
    print(" 1. Feladat")

    szam = int(input("Kérek egy páros számot"))

    while szam % 2 != 0:
        print("Ez nem páros! PÁROS számot kérek!", szam)
        szam = int(input("Kérek egy páros számot"))

    print(szam)

""" 2. Feladat """

def masodik_feladat():
    print(" 2. Feladat")
    i = 0
    x = 0
    szamok = []
    while i < 13:
        szamok.append(random.randint(10,150))
        if szamok[i] % 3 == 0:
            x += 1
        i += 1 

    print(szamok)
    print(f"A számok között {x} db 3-mal osztható van")

""" 3. Feladat"""

def harmadik_feladat(text:str, n:int):
    print(" 3. Feladat")
    if len(text) < n:
        print(f"Nincs {n}. karakter!")
    else:
        print(f"A szöveg {n}. karaktere {text[n - 1]} - {3 * text[n - 1].upper()}")


""" 4. Feladat """
def negyedik_feladat():
    print(" 4. Feladat")
    nevek = []
    nev = ""
    while not (nev == "@"):
        nev = str(input("Adjon meg egy nevet"))
        nevek.append(nev)
    print(f"A felhasználó {len(nevek)-1} nevet adott meg")

""" 5. Feladat """

def otodik_feladat():
    print(" 5. Feladat")
    i = True
    felhasznalo_tippje = ""
    while not ((felhasznalo_tippje == "kő") or (felhasznalo_tippje == "papír") or (felhasznalo_tippje == "olló")):
        felhasznalo_tippje = str(input("Kő, Papír, Olló"))
        felhasznalo_tippje = felhasznalo_tippje.lower()

    gep_tippje = random.randint(1,3)

    if (felhasznalo_tippje == "kő" and gep_tippje == 3) or (felhasznalo_tippje == "papír" and gep_tippje == 1) or (felhasznalo_tippje == "olló" and gep_tippje == 2):
        print("A felhasználó győzőtt")
    elif (felhasznalo_tippje == "kő" and gep_tippje == 2) or (felhasznalo_tippje == "papír" and gep_tippje == 3) or (felhasznalo_tippje == "olló" and gep_tippje == 1):
        print("A gép győzőtt")
    elif (felhasznalo_tippje == "kő" and gep_tippje == 1) or (felhasznalo_tippje == "papír" and gep_tippje == 2) or (felhasznalo_tippje == "olló" and gep_tippje == 3):
        print("Döntetlen")





