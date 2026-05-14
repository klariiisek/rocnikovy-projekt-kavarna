import django
import os
import sqlite3

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kavarna.settings')
django.setup()

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [row[0] for row in cursor.fetchall()]

print("Tabulky v databázi:")
for table in sorted(tables):
    if 'katalog' in table or 'seznamHracu' in table:
        print(f"  ✓ {table}")

if any('katalog' in t for t in tables):
    print("\n✅ Tabulky mají správný prefix 'katalog'!")
elif any('seznamHracu' in t for t in tables):
    print("\n❌ Tabulky mají starý prefix 'seznamHracu'!")
else:
    print("\n⚠️ Žádné tabulky s prefixy katalog/seznamHracu")
