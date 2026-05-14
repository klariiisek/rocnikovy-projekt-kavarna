import os
import sys
import django

# Nastavíme Django projekt (aktuální workspace)
sys.path.insert(0, r'c:\Users\klara\OneDrive\skola\pvy\Kavarna')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kavarna.settings')
django.setup()

from katalog.models import Kavarna, Napoj, NealkoNapoj, Barista, Objednavka
from datetime import datetime, timedelta
from decimal import Decimal

# Smazání starých dat
Objednavka.objects.all().delete()
Barista.objects.all().delete()
Napoj.objects.all().delete()
NealkoNapoj.objects.all().delete()
Kavarna.objects.all().delete()

# Vytvoření jedné kavárny
kavarna1 = Kavarna.objects.create(
    nazev="Kavárna U Kaktusů",
    mesto="Praha",
    adresa="Nerudova 45",
    otevira_se="07:00",
    zatvira_se="20:00",
    telefon="222 222 222"
)

# Vytvoření nápojů
napoj1 = Napoj.objects.create(
    nazev="Espresso",
    popis="Silné Italské espresso s plnou chutí",
    typ="horký",
    cena=Decimal("45.00"),
    kavarna=kavarna1
)

napoj2 = Napoj.objects.create(
    nazev="Cappuccino",
    popis="Espresso s teplým mlékem a mléčnou pěnou",
    typ="horký",
    cena=Decimal("65.00"),
    kavarna=kavarna1
)

napoj3 = Napoj.objects.create(
    nazev="Iced Coffee",
    popis="Studená káva se ledem a syrupem",
    typ="studený",
    cena=Decimal("55.00"),
    kavarna=kavarna1
)

napoj4 = Napoj.objects.create(
    nazev="Matcha Latte",
    popis="Zelený čaj matcha s horkou vláčkou",
    typ="horký",
    cena=Decimal("75.00"),
    kavarna=kavarna1
)

napoj5 = Napoj.objects.create(
    nazev="Smoothie Bowl",
    popis="Smíchané ovoce s granolou a kokosem",
    typ="studený",
    cena=Decimal("85.00"),
    kavarna=kavarna1
)

# Vytvoření nealko nápojů
nealko1 = NealkoNapoj.objects.create(
    nazev="Cola",
    popis="Klasická perlivá cola",
    cena=Decimal("35.00"),
    objem_ml=330,
    kavarna=kavarna1
)

nealko2 = NealkoNapoj.objects.create(
    nazev="Džus",
    popis="Pomerančový džus z čerstvého ovoce",
    cena=Decimal("39.00"),
    objem_ml=250,
    kavarna=kavarna1
)

nealko3 = NealkoNapoj.objects.create(
    nazev="Fanta",
    popis="Pomerančová limonáda",
    cena=Decimal("35.00"),
    objem_ml=330,
    kavarna=kavarna1
)

nealko4 = NealkoNapoj.objects.create(
    nazev="Sprite",
    popis="Citronovo-limetková limonáda",
    cena=Decimal("35.00"),
    objem_ml=330,
    kavarna=kavarna1
)

nealko5 = NealkoNapoj.objects.create(
    nazev="Coca-Cola",
    popis="Tradiční cola nápoj",
    cena=Decimal("35.00"),
    objem_ml=330,
    kavarna=kavarna1
)

# Vytvoření baristů
barista1 = Barista.objects.create(
    jmeno="Jana",
    prijmeni="Kočová",
    datum_narozeni="1995-03-15",
    email="jana.kocova@kavarna.cz",
    telefon="775 111 111",
    kavarna=kavarna1,
    datum_nastupu="2023-01-15"
)

barista2 = Barista.objects.create(
    jmeno="Petr",
    prijmeni="Novotný",
    datum_narozeni="1998-07-22",
    email="petr.novotny@kavarna.cz",
    kavarna=kavarna1,
    datum_nastupu="2023-06-01"
)

barista3 = Barista.objects.create(
    jmeno="Alena",
    prijmeni="Svobodová",
    datum_narozeni="2000-11-08",
    email="alena.svobodova@kavarna.cz",
    telefon="774 222 222",
    kavarna=kavarna1,
    datum_nastupu="2024-02-01"
)

# Vytvoření objednávek
dnes = datetime.now()

objednavka1 = Objednavka.objects.create(
    napoj=napoj1,
    barista=barista1,
    pocet_porci=2,
    celkova_cena=Decimal("90.00"),
    poznamka="Bez cukru"
)

objednavka2 = Objednavka.objects.create(
    napoj=napoj2,
    barista=barista2,
    pocet_porci=1,
    celkova_cena=Decimal("65.00"),
    poznamka=""
)

objednavka3 = Objednavka.objects.create(
    napoj=napoj3,
    barista=barista3,
    pocet_porci=3,
    celkova_cena=Decimal("165.00"),
    poznamka="Extra led"
)

objednavka4 = Objednavka.objects.create(
    napoj=napoj4,
    barista=barista1,
    pocet_porci=1,
    celkova_cena=Decimal("75.00"),
    poznamka="Bez lattea"
)

objednavka5 = Objednavka.objects.create(
    napoj=napoj5,
    barista=barista3,
    pocet_porci=2,
    celkova_cena=Decimal("170.00"),
    poznamka="Bez kokosU"
)

print("✅ Vzorová data byla úspěšně vytvořena!")
print(f"  - {Kavarna.objects.count()} kavárna")
print(f"  - {Napoj.objects.count()} nápojů")
print(f"  - {NealkoNapoj.objects.count()} nealko nápojů")
print(f"  - {Barista.objects.count()} baristů")
print(f"  - {Objednavka.objects.count()} objednávek")
