from django.db import models

# Modele dla Oracle

class Produkt(models.Model):
    id = models.AutoField(primary_key=True, db_column='id')
    nazwa = models.CharField(max_length=255, db_column='nazwa')
    cena = models.DecimalField(max_digits=10, decimal_places=2, db_column='cena')
    opis = models.CharField(max_length=255, null=True, blank=True, db_column='opis')

    class Meta:
        db_table = 'produkty'


class Stanowisko(models.Model):
    id = models.AutoField(primary_key=True, db_column='id')
    stanowisko = models.CharField(max_length=100, db_column='stanowisko')
    opis = models.CharField(max_length=255, null=True, blank=True, db_column='opis')

    class Meta:
        db_table = 'stanowisko'


class Pracownik(models.Model):
    id = models.AutoField(primary_key=True, db_column='id')
    imie = models.CharField(max_length=100, db_column='imie')
    nazwisko = models.CharField(max_length=100, db_column='nazwisko')
    id_stanowiska = models.ForeignKey(
        Stanowisko,
        on_delete=models.CASCADE,
        db_column='id_stanowiska'
    )

    class Meta:
        db_table = 'pracownicy'


class Sprzedaz(models.Model):
    id = models.AutoField(primary_key=True, db_column='id')
    id_pracownika = models.ForeignKey(
        Pracownik,
        on_delete=models.SET_NULL,
        null=True,
        db_column='id_pracownika'
    )
    id_produktu = models.ForeignKey(
        Produkt,
        on_delete=models.CASCADE,
        db_column='id_produktu'
    )
    data_sprzedazy = models.DateTimeField(db_column='data_sprzedazy')

    class Meta:
        db_table = 'sprzedaz'