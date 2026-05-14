# Kavárna - Ročníkový Projekt

Webová aplikace pro správu jedné konkrétní kavárny, jejího menu, baristů a objednávek, vytvořená v Djangu.

## 📋 Popis projektu

Projekt je zaměřen na tvorbu webové aplikace pro správu jedné kavárny. Aplikace umožňuje:

- **Správu informací o kavárně** - přehled adresy, otevírací doby a kontaktu
- **Správu nápojů** - vedení menu s nápoji, jejich typy a ceny
- **Správu nealko nápojů** - samostatný přehled limonád a balených nealko nápojů
- **Správu zaměstnanců** - vedení informací o baristech
- **Správu objednávek** - záznam o vyřešených objednávkách

## 🏗️ Datový model

Projekt obsahuje 4 propojené datové modely:

### 1. **Kavárna** (Kavarna)
- Název kavárny
- Město
- Adresa
- Otevírací a zavírací doba
- Telefonní číslo

### 2. **Nápoj** (Napoj)
- Název nápoje
- Popis
- Typ (horký, studený, alkoholický)
- Cena v Kč
- Vztah: Patří do jedné kavárny (FK)

### 3. **Nealko nápoj** (NealkoNapoj)
- Název nealko nápoje
- Popis
- Cena v Kč
- Objem v ml
- Vztah: Patří do jedné kavárny (FK)

### 4. **Barista** (Barista)
- Jméno a příjmení
- Datum narození
- Email
- Telefonní číslo
- Datum nástupu
- Vztah: Pracuje v jedné kavárně (FK)

### 5. **Objednávka** (Objednavka)
- Objednaný nápoj (FK)
- Obsluha/Barista (FK)
- Počet porcí
- Celková cena
- Poznámka
- Datum objednávky

## 🚀 Spuštění aplikace

### Požadavky
- Python 3.8+
- Django 6.0.5
- Venv (virtuální prostředí)

### Instalace

1. **Naklonujte repozitář:**
```bash
git clone https://github.com/vase-uzivatelske-jmeno/DjangoProject-master.git
cd DjangoProject-master
```

2. **Vytvořte virtuální prostředí:**
```bash
python -m venv venv
```

3. **Aktivujte virtuální prostředí:**
   - Na Windows:
   ```bash
   venv\Scripts\activate
   ```
   - Na Linuxu/Mac:
   ```bash
   source venv/bin/activate
   ```

4. **Nainstalujte závislosti:**
```bash
pip install -r requirements.txt
```

5. **Vytvořte databázi a spusťte migrace:**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Vytvořte superuživatele:**
```bash
python manage.py createsuperuser
```

7. **Spusťte vývojový server:**
```bash
python manage.py runserver
```

Aplikace bude dostupná na: **http://127.0.0.1:8000/**

## 🔐 Přístup do administrace

1. Jděte na **http://127.0.0.1:8000/admin/**
2. Přihlaste se svými přihlašovacími údaji (superuživatel)
3. Zde můžete spravovat všechny data

## 📄 Stránky aplikace

- **Úvodní stránka** (`/`) - Přehled statistik a základních informací o kavárně
- **O kavárně** (`/o-kavarne/`) - Detailní pohled na jedinou kavárnu včetně nápojů a baristů
- **Seznam nápojů** (`/napoje/`) - Výpis všech nápojů
- **Detail nápoje** (`/napoj/<id>/`) - Detailní pohled na nápoj včetně objednávek
- **Nealko nápoje** (`/nealko/`) - Výpis nealkoholických nápojů jako Cola, Fanta nebo Sprite
- **Detail nealko nápoje** (`/nealko/<id>/`) - Detailní pohled na nealko nápoj
- **Seznam baristů** (`/baristi/`) - Výpis všech zaměstnanců
- **Detail baristy** (`/barista/<id>/`) - Detailní pohled na baristu včetně jeho objednávek

## 📦 Struktura projektu

```
DjangoProject-master/
├── manage.py              # Správa Django projektu
├── requirements.txt       # Seznam závislostí
├── .gitignore            # Soubor pro ignorování v gitu
├── README.md             # Tato dokumentace
├── db.sqlite3            # SQLite databáze
├── DjangoProject/         # Konfigurace projektu
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── katalog/           # Hlavní aplikace
    ├── models.py         # Datové modely
    ├── views.py          # Zobrazovací funkce
    ├── urls.py           # URL routování
    ├── admin.py          # Administrační rozhraní
    ├── templates/        # HTML šablony
    │   └── katalog/
    │       ├── base.html
    │       ├── index.html
    │       ├── seznam_kavarny.html
    │       ├── detail_kavarny.html
    │       ├── seznam_napoju.html
    │       ├── detail_napoje.html
    │       ├── seznam_baristů.html
    │       └── detail_baristy.html
    └── migrations/       # Migrační soubory
        └── 0001_initial.py
```

## 👨‍💻 Autor

Ročníkový projekt - Škola (2026)

## 📝 Licence

Projekt je vytvořen pro vzdělávací účely.

## 🤝 Kontakt

Máte otázky? Neváhejte se ozvat!
