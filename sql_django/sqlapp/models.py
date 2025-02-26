from django.db import models

# Modele dla MySQL
class ProduktMySQL(models.Model):
    nazwa = models.CharField(max_length=255)
    cena = models.DecimalField(max_digits=10, decimal_places=2)
    opis = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'produkty'
        app_label = 'mysql'

class StanowiskoMySQL(models.Model):
    stanowisko = models.CharField(max_length=100)
    opis = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'stanowisko'
        app_label = 'mysql'

class PracownikMySQL(models.Model):
    imie = models.CharField(max_length=100)
    nazwisko = models.CharField(max_length=100)
    id_stanowiska = models.ForeignKey(StanowiskoMySQL, on_delete=models.CASCADE)

    class Meta:
        db_table = 'pracownicy'
        app_label = 'mysql'

class SprzedazMySQL(models.Model):
    id_pracownika = models.ForeignKey(PracownikMySQL, on_delete=models.SET_NULL, null=True)
    id_produktu = models.ForeignKey(ProduktMySQL, on_delete=models.CASCADE)
    data_sprzedazy = models.DateTimeField()

    class Meta:
        db_table = 'sprzedaz'
        app_label = 'mysql'

# Modele dla Oracle
class ProduktOracle(models.Model):
    nazwa = models.CharField(max_length=255)
    cena = models.DecimalField(max_digits=10, decimal_places=2)
    opis = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'produkty'
        app_label = 'oracle'

class StanowiskoOracle(models.Model):
    stanowisko = models.CharField(max_length=100)
    opis = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'stanowisko'
        app_label = 'oracle'

class PracownikOracle(models.Model):
    imie = models.CharField(max_length=100)
    nazwisko = models.CharField(max_length=100)
    id_stanowiska = models.ForeignKey(StanowiskoOracle, on_delete=models.CASCADE)

    class Meta:
        db_table = 'pracownicy'
        app_label = 'oracle'

class SprzedazOracle(models.Model):
    id_pracownika = models.ForeignKey(PracownikOracle, on_delete=models.SET_NULL, null=True)
    id_produktu = models.ForeignKey(ProduktOracle, on_delete=models.CASCADE)
    data_sprzedazy = models.DateTimeField()

    class Meta:
        db_table = 'sprzedaz'
        app_label = 'oracle'

# Modele dla MSSQL
class ProduktMSSQL(models.Model):
    nazwa = models.CharField(max_length=255)
    cena = models.DecimalField(max_digits=10, decimal_places=2)
    opis = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'produkty'
        app_label = 'msssql'

class StanowiskoMSSQL(models.Model):
    stanowisko = models.CharField(max_length=100)
    opis = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'stanowisko'
        app_label = 'msssql'

class PracownikMSSQL(models.Model):
    imie = models.CharField(max_length=100)
    nazwisko = models.CharField(max_length=100)
    id_stanowiska = models.ForeignKey(StanowiskoMSSQL, on_delete=models.CASCADE)

    class Meta:
        db_table = 'pracownicy'
        app_label = 'msssql'

class SprzedazMSSQL(models.Model):
    id_pracownika = models.ForeignKey(PracownikMSSQL, on_delete=models.SET_NULL, null=True)
    id_produktu = models.ForeignKey(ProduktMSSQL, on_delete=models.CASCADE)
    data_sprzedazy = models.DateTimeField()

    class Meta:
        db_table = 'sprzedaz'
        app_label = 'msssql'