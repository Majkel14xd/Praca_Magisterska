import random
import os
from faker import Faker

fake = Faker()

def generate_insert_statements():
    insert_statements = []

    # Generowanie danych dla tabeli produkty
    for i in range(1000):
        nazwa = fake.word()
        cena = round(random.uniform(10, 1000), 2)
        opis = fake.sentence()
        insert_statements.append(f"INSERT INTO produkty (nazwa, cena, opis) VALUES ('{nazwa}', {cena}, '{opis}');")

    # Generowanie danych dla tabeli stanowisko
    for i in range(10):
        stanowisko = fake.job()
        opis = fake.sentence()
        insert_statements.append(f"INSERT INTO stanowisko (stanowisko, opis) VALUES ('{stanowisko}', '{opis}');")

    # Generowanie danych dla tabeli pracownicy
    for i in range(1000):
        imie = fake.first_name()
        nazwisko = fake.last_name()
        id_stanowiska = random.randint(1, 10)
        insert_statements.append(f"INSERT INTO pracownicy (imie, nazwisko, id_stanowiska) VALUES ('{imie}', '{nazwisko}', {id_stanowiska});")

    # Generowanie danych dla tabeli sprzedaz
    for i in range(8000):
        id_pracownika = random.randint(1, 1000)
        id_produktu = random.randint(1, 1000)
        data_sprzedazy = fake.date_time_this_decade()
        insert_statements.append(f"INSERT INTO sprzedaz (id_pracownika, id_produktu, data_sprzedazy) VALUES ({id_pracownika}, {id_produktu}, '{data_sprzedazy}');")

    return insert_statements

def save_to_file(statements, filename):
    # Tworzenie katalogu, jeśli nie istnieje
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w', encoding='utf-8') as f:
        for statement in statements:
            f.write(statement + '\n')

if __name__ == "__main__":
    insert_statements = generate_insert_statements()
    current_dir = os.path.dirname(os.path.abspath(__file__))
    output_file = os.path.join(current_dir, 'INSERT_INTO_MSSQL.sql')
    save_to_file(insert_statements, output_file)