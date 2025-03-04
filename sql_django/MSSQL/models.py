from django.db import models

# Modele dla MSSQL

class produkty(models.Model):
    nazwa = models.CharField(max_length=255,db_column='nazwa')
    cena = models.DecimalField(max_digits=10, decimal_places=2,db_column='cena')
    opis = models.CharField(max_length=255, null=True, blank=True,db_column='opis')

    class Meta:
        db_table = 'produkty'

class stanowisko(models.Model):
    stanowisko = models.CharField(max_length=100,db_column='stanowisko')
    opis = models.CharField(max_length=255, null=True, blank=True,db_column='opis')

    class Meta:
        db_table = 'stanowisko'

class pracownicy(models.Model):
    imie = models.CharField(max_length=100,db_column='imie')
    nazwisko = models.CharField(max_length=100,db_column='nazwisko')
    id_stanowiska = models.ForeignKey(stanowisko, on_delete=models.CASCADE,db_column='id_stanowiska')

    class Meta:
        db_table = 'pracownicy'

class sprzedaz(models.Model):
    id_pracownika = models.ForeignKey(pracownicy, on_delete=models.SET_NULL, null=True, db_column='id_pracownika')
    id_produktu = models.ForeignKey(produkty, on_delete=models.CASCADE,db_column='id_produktu')
    data_sprzedazy = models.DateTimeField(db_column='data_sprzedazy')

    class Meta:
        db_table = 'sprzedaz'