from django.db import models

# Modele dla Oracle
class produkty(models.Model):
    nazwa = models.CharField(max_length=255)
    cena = models.DecimalField(max_digits=10, decimal_places=2)
    opis = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'produkty'

class stanowisko(models.Model):
    stanowisko = models.CharField(max_length=100)
    opis = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'stanowisko'

class pracownicy(models.Model):
    imie = models.CharField(max_length=100)
    nazwisko = models.CharField(max_length=100)
    id_stanowiska = models.ForeignKey(stanowisko, on_delete=models.CASCADE)

    class Meta:
        db_table = 'pracownicy'

class sprzedaz(models.Model):
    id_pracownika = models.ForeignKey(pracownicy, on_delete=models.SET_NULL, null=True)
    id_produktu = models.ForeignKey(produkty, on_delete=models.CASCADE)
    data_sprzedazy = models.DateTimeField()

    class Meta:
        db_table = 'sprzedaz'
