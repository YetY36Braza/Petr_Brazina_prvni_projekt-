# -------------------------
# TEXTY K ANALÝZE
# -------------------------
TEXTY = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',

    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',

    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

# -------------------------
# REGISTROVANÍ UŽIVATELÉ
# -------------------------
UZIVATELE = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

# -------------------------
# PŘIHLÁŠENÍ UŽIVATELE
# -------------------------
uzivatel = input("uživatelské jméno: ")
heslo = input("heslo: ")

if UZIVATELE.get(uzivatel) != heslo:
    print("Neregistrovaný uživatel, program se ukončuje...")
    exit()

print("-" * 40)
print(f"Vítej v aplikaci, {uzivatel}")
print(f"Máme {len(TEXTY)} texty, které je možné analyzovat.")
print("-" * 40)

# -------------------------
# VÝBĚR TEXTU
# -------------------------
volba = input(f"Zadej číslo od 1 do {len(TEXTY)} pro výběr textu: ")

if not volba.isdigit():
    print("Neplatný vstup, program se ukončuje...")
    exit()

volba = int(volba)

if volba < 1 or volba > len(TEXTY):
    print("Neplatné číslo, program se ukončuje...")
    exit()

text = TEXTY[volba - 1]

# -------------------------
# ANALÝZA TEXTU
# -------------------------
slova = text.split()
cista_slova = [slovo.strip(",.?!") for slovo in slova]

pocet_slov = len(cista_slova)
pocet_titlecase = sum(1 for s in cista_slova if s.istitle())
pocet_velka = sum(1 for s in cista_slova if s.isupper() and s.isalpha())
pocet_mala = sum(1 for s in cista_slova if s.islower())
pocet_cisel = sum(1 for s in cista_slova if s.isdigit())
soucet_cisel = sum(int(s) for s in cista_slova if s.isdigit())

print(f"Text obsahuje {pocet_slov} slov.")
print(f"Počet slov začínajících velkým písmenem: {pocet_titlecase}")
print(f"Počet slov psaných VELKÝMI písmeny: {pocet_velka}")
print(f"Počet slov psaných malými písmeny: {pocet_mala}")
print(f"Počet číselných řetězců: {pocet_cisel}")
print(f"Součet všech čísel v textu je: {soucet_cisel}")
print("-" * 40)

# -------------------------
# GRAF DÉLEK SLOV
# -------------------------
delky = {}
for s in cista_slova:
    delky[len(s)] = delky.get(len(s), 0) + 1

print("DÉL| VÝSKYTY              |POČET")
print("-" * 40)
for delka in sorted(delky):
    hvezdy = "*" * delky[delka]
    print(f"{delka:>3}| {hvezdy:<20} |{delky[delka]}")
