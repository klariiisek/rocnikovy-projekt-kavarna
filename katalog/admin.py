from django.contrib import admin
from .models import Kavarna, Napoj, NealkoNapoj, Barista, Objednavka


@admin.register(Kavarna)
class KavarnaAdmin(admin.ModelAdmin):
    list_display = ['nazev', 'mesto', 'adresa', 'otevira_se', 'zatvira_se']
    list_filter = ['mesto']
    search_fields = ['nazev', 'adresa', 'mesto']
    fieldsets = (
        ('Základní informace', {
            'fields': ('nazev', 'mesto', 'adresa')
        }),
        ('Otevírací doba', {
            'fields': ('otevira_se', 'zatvira_se')
        }),
        ('Kontakt', {
            'fields': ('telefon',)
        }),
    )


@admin.register(Napoj)
class NapojAdmin(admin.ModelAdmin):
    list_display = ['nazev', 'typ', 'cena', 'kavarna']
    list_filter = ['typ', 'kavarna', 'cena']
    search_fields = ['nazev', 'popis']
    fieldsets = (
        ('Základní informace', {
            'fields': ('nazev', 'popis')
        }),
        ('Parametry', {
            'fields': ('typ', 'cena', 'kavarna')
        }),
    )


@admin.register(NealkoNapoj)
class NealkoNapojAdmin(admin.ModelAdmin):
    list_display = ['nazev', 'cena', 'objem_ml', 'kavarna']
    list_filter = ['kavarna', 'cena']
    search_fields = ['nazev', 'popis']
    fieldsets = (
        ('Základní informace', {
            'fields': ('nazev', 'popis')
        }),
        ('Parametry', {
            'fields': ('cena', 'objem_ml', 'kavarna')
        }),
    )


@admin.register(Barista)
class BaristaAdmin(admin.ModelAdmin):
    list_display = ['jmeno', 'prijmeni', 'datum_narozeni', 'kavarna', 'datum_nastupu']
    list_filter = ['kavarna', 'datum_nastupu']
    search_fields = ['jmeno', 'prijmeni', 'email']
    fieldsets = (
        ('Osobní informace', {
            'fields': ('jmeno', 'prijmeni', 'datum_narozeni')
        }),
        ('Kontakt', {
            'fields': ('email', 'telefon')
        }),
        ('Pracovní informace', {
            'fields': ('kavarna', 'datum_nastupu')
        }),
    )


@admin.register(Objednavka)
class ObjednavkaAdmin(admin.ModelAdmin):
    list_display = ['napoj', 'pocet_porci', 'celkova_cena', 'barista', 'datum_objednavky']
    list_filter = ['datum_objednavky', 'napoj', 'barista']
    search_fields = ['napoj__nazev', 'poznamka']
    readonly_fields = ['datum_objednavky']
    fieldsets = (
        ('Objednaný nápoj', {
            'fields': ('napoj', 'pocet_porci', 'celkova_cena')
        }),
        ('Obsluha', {
            'fields': ('barista',)
        }),
        ('Informace', {
            'fields': ('datum_objednavky', 'poznamka')
        }),
    )