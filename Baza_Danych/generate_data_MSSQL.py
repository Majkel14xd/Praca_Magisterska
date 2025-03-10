import random
import os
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

def generate_insert_statements(db_type, data):
    insert_statements = []
    
    if db_type == "MSSQL":
        use_db = "USE [djangosql];\n"
        separator = "\nGO\n"
    else:
        use_db = ""
        separator = ""

    for nazwa, cena, opis in data["produkty"]:
        insert_statements.append(f"{use_db}INSERT INTO produkty (nazwa, cena, opis) VALUES ('{nazwa}', {cena}, '{opis}');{separator}")

    for stanowisko, opis in data["stanowisko"]:
        insert_statements.append(f"{use_db}INSERT INTO stanowisko (stanowisko, opis) VALUES ('{stanowisko}', '{opis}');{separator}")

    for imie, nazwisko, id_stanowiska in data["pracownicy"]:
        insert_statements.append(f"{use_db}INSERT INTO pracownicy (imie, nazwisko, id_stanowiska) VALUES ('{imie}', '{nazwisko}', {id_stanowiska});{separator}")

    for id_pracownika, id_produktu, data_sprzedazy in data["sprzedaz"]:
        insert_statements.append(f"{use_db}INSERT INTO sprzedaz (id_pracownika, id_produktu, data_sprzedazy) VALUES ({id_pracownika}, {id_produktu}, '{data_sprzedazy}');{separator}")
    
    return insert_statements

def save_to_file(statements, filename):
    directory = os.path.dirname(filename)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(filename, 'w', encoding='utf-8') as f:
        for statement in statements:
            f.write(statement + '\n')

if __name__ == "__main__":
    data = generate_data()
    for db in ["MSSQL", "MySQL", "Oracle"]:
        insert_statements = generate_insert_statements(db, data)
        output_file = f"Insert_Into_{db}.sql"
        save_to_file(insert_statements, output_file)
        print(f"Plik {output_file} został wygenerowany.")