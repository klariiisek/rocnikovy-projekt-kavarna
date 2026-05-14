from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Volby pro typ nápoje
TYP_NAPOJE = [
    ('horký', 'Horký nápoj'),
    ('studený', 'Studený nápoj'),
    ('alkoholický', 'Alkoholický nápoj'),
]


class Kavarna(models.Model):
    """Model pro reprezentaci kavárny"""
    nazev = models.CharField(
        max_length=100,
        verbose_name='Název kavárny',
        help_text='Zadejte název kavárny',
        error_messages={'blank': 'Název kavárny musí být vyplněn'}
    )
    mesto = models.CharField(
        max_length=50,
        verbose_name='Město',
        help_text='Zadejte město, kde se kavárna nachází',
        error_messages={'blank': 'Město musí být vyplněno'}
    )
    adresa = models.CharField(
        max_length=100,
        verbose_name='Adresa',
        help_text='Zadejte ulici a číslo popisné',
        error_messages={'blank': 'Adresa musí být vyplněna'}
    )
    otevira_se = models.TimeField(
        verbose_name='Otevírá se',
        help_text='Zadejte čas otevření',
        default='07:00'
    )
    zatvira_se = models.TimeField(
        verbose_name='Zavírá se',
        help_text='Zadejte čas zavření',
        default='20:00'
    )
    telefon = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='Telefonní číslo'
    )

    class Meta:
        ordering = ['nazev']
        verbose_name = 'Kavárna'
        verbose_name_plural = 'Kavárny'

    def __str__(self):
        return f'{self.nazev} ({self.mesto})'


class Napoj(models.Model):
    """Model pro reprezentaci nápoje na jídelním lístku"""
    nazev = models.CharField(
        max_length=100,
        verbose_name='Název nápoje',
        help_text='Zadejte název nápoje',
        error_messages={'blank': 'Název nápoje musí být vyplněn'}
    )
    popis = models.TextField(
        verbose_name='Popis',
        blank=True,
        help_text='Podrobný popis nápoje (ingredience, příprava)'
    )
    typ = models.CharField(
        max_length=20,
        choices=TYP_NAPOJE,
        verbose_name='Typ nápoje',
        help_text='Vyberte typ nápoje'
    )
    cena = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Cena (Kč)',
        help_text='Zadejte cenu nápoje v Kč'
    )
    kavarna = models.ForeignKey(
        Kavarna,
        on_delete=models.CASCADE,
        related_name='napoje',
        verbose_name='Kavárna'
    )

    class Meta:
        ordering = ['nazev']
        verbose_name = 'Nápoj'
        verbose_name_plural = 'Nápoje'

    def __str__(self):
        return f'{self.nazev} ({self.cena} Kč)'


class NealkoNapoj(models.Model):
    """Model pro nealkoholické nápoje v nabídce kavárny"""
    nazev = models.CharField(
        max_length=100,
        verbose_name='Název nealko nápoje',
        help_text='Zadejte název nealkoholického nápoje',
        error_messages={'blank': 'Název nealko nápoje musí být vyplněn'}
    )
    popis = models.TextField(
        verbose_name='Popis',
        blank=True,
        help_text='Krátký popis nealko nápoje'
    )
    cena = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name='Cena (Kč)',
        help_text='Zadejte cenu nápoje v Kč'
    )
    objem_ml = models.PositiveIntegerField(
        default=330,
        verbose_name='Objem (ml)',
        help_text='Zadejte objem nápoje v mililitrech'
    )
    kavarna = models.ForeignKey(
        Kavarna,
        on_delete=models.CASCADE,
        related_name='nealko_napoje',
        verbose_name='Kavárna'
    )

    class Meta:
        ordering = ['nazev']
        verbose_name = 'Nealko nápoj'
        verbose_name_plural = 'Nealko nápoje'

    def __str__(self):
        return f'{self.nazev} ({self.cena} Kč)'


class Barista(models.Model):
    """Model pro reprezentaci baristy pracujícího v kavárně"""
    jmeno = models.CharField(
        max_length=50,
        verbose_name='Jméno',
        help_text='Zadejte jméno baristy',
        error_messages={'blank': 'Jméno musí být vyplněno'}
    )
    prijmeni = models.CharField(
        max_length=50,
        verbose_name='Příjmení',
        help_text='Zadejte příjmení baristy',
        error_messages={'blank': 'Příjmení musí být vyplněno'}
    )
    datum_narozeni = models.DateField(
        verbose_name='Datum narození',
        help_text='Zadejte datum narození'
    )
    email = models.EmailField(
        verbose_name='Email',
        blank=True,
        null=True
    )
    telefon = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='Telefonní číslo'
    )
    kavarna = models.ForeignKey(
        Kavarna,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='baristy',
        verbose_name='Kavárna'
    )
    datum_nastupu = models.DateField(
        verbose_name='Datum nástupu',
        help_text='Zadejte datum, kdy barista nastoupil'
    )

    class Meta:
        ordering = ['prijmeni', 'jmeno']
        verbose_name = 'Barista'
        verbose_name_plural = 'Baristy'

    def __str__(self):
        return f'{self.jmeno} {self.prijmeni}'


class Objednavka(models.Model):
    """Model pro reprezentaci objednávky v kavárně"""
    napoj = models.ForeignKey(
        Napoj,
        on_delete=models.CASCADE,
        related_name='objednavky',
        verbose_name='Nápoj'
    )
    barista = models.ForeignKey(
        Barista,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='objednavky',
        verbose_name='Barista'
    )
    pocet_porci = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        verbose_name='Počet porcí'
    )
    datum_objednavky = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Datum objednávky'
    )
    celkova_cena = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Celková cena (Kč)'
    )
    poznamka = models.TextField(
        blank=True,
        null=True,
        verbose_name='Poznámka',
        help_text='Zvláštní požadavky (bez cukru, bez mléka, atd.)'
    )

    class Meta:
        ordering = ['-datum_objednavky']
        verbose_name = 'Objednávka'
        verbose_name_plural = 'Objednávky'

    def __str__(self):
        return f'{self.napoj} - {self.pocet_porci} ks ({self.datum_objednavky})'