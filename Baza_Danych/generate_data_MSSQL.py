import random
import os
import csv
from faker import Faker

fake = Faker()

def generate_data():
    data = {
        "produkty": [],
        "stanowisko": [],
        "pracownicy": [],
        "sprzedaz": []
    }

    for i in range(1000):
        nazwa = fake.word()
        cena = round(random.uniform(10, 1000), 2)
        opis = fake.sentence()
        data["produkty"].append((nazwa, cena, opis))

    for i in range(10):
        stanowisko = fake.job()
        opis = fake.sentence()
        data["stanowisko"].append((stanowisko, opis))

    for i in range(1000):
        imie = fake.first_name()
        nazwisko = fake.last_name()
        id_stanowiska = random.randint(1, 10)
        data["pracownicy"].append((imie, nazwisko, id_stanowiska))

    for i in range(8000):
        id_pracownika = random.randint(1, 1000)
        id_produktu = random.randint(1, 1000)
        data_sprzedazy = fake.date_time_this_decade().strftime('%Y-%m-%d %H:%M:%S')
        data["sprzedaz"].append((id_pracownika, id_produktu, data_sprzedazy))
    
    return data

def save_to_csv(data):
    script_dir = os.path.dirname(__file__)  # Pobierz ścieżkę folderu skryptu

    with open(os.path.join(script_dir, 'dane_produkty.csv'), mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['nazwa', 'cena', 'opis'])
        writer.writerows(data["produkty"])

    with open(os.path.join(script_dir, 'dane_stanowisko.csv'), mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['stanowisko', 'opis'])
        writer.writerows(data["stanowisko"])

    with open(os.path.join(script_dir, 'dane_pracownicy.csv'), mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['imie', 'nazwisko', 'id_stanowiska'])
        writer.writerows(data["pracownicy"])

    with open(os.path.join(script_dir, 'dane_sprzedaz.csv'), mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['id_pracownika', 'id_produktu', 'data_sprzedazy'])
        writer.writerows(data["sprzedaz"])

if __name__ == "__main__":
    data = generate_data()
    save_to_csv(data)