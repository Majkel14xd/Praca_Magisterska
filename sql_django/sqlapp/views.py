from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.safestring import mark_safe
from django.db import connections
from MSSQL.models import Stanowisko as StanowiskoMSSQL, Pracownik as PracownikMSSQL, Produkt as ProduktMSSQL, Sprzedaz as SprzedazMSSQL
from MySQL.models import Stanowisko as StanowiskoMySQL, Pracownik as PracownikMySQL, Produkt as ProduktMySQL, Sprzedaz as SprzedazMySQL
from Oracle.models import Stanowisko as StanowiskoOracle, Pracownik as PracownikOracle, Produkt as ProduktOracle, Sprzedaz as SprzedazOracle
from django.db import transaction
import time
import psutil
import os
import csv
import threading
from django.db.models import Count, Sum
from django.http import JsonResponse
from faker import Faker
import random
def index(request):
    return render(request, "index.html")

def indexmysql(request):
    return render(request, "MySQL/index-mysql.html")

def indexoracle(request):
    return render(request, "Oracle/index-oracle.html")

def indexmssql(request):
    return render(request, "MSSQL/index-mssql.html")

def CRUDmssql(request):
    return render(request, "MSSQL/CRUD-mssql.html")

def SQLInjectionmssql(request):
    return render(request, "MSSQL/SQL_Injection-mssql.html")

def Transactionmssql(request):
    return render(request, "MSSQL/Transaction-mssql.html")

def CRUDmysql(request):
    return render(request, "MySQL/CRUD-mysql.html")

def SQLInjectionmysql(request):
    return render(request, "MySQL/SQL_Injection-mysql.html")

def Transactionmysql(request):
    return render(request, "MySQL/Transaction-mysql.html")

def CRUDmssql(request):
    return render(request, "MSSQL/CRUD-mssql.html")

def SQLInjectionoracle(request):
    return render(request, "Oracle/SQL_Injection-oracle.html")

def Transactionoracle(request):
    return render(request, "Oracle/Transaction-oracle.html")

def CRUDoracle(request):
    return render(request, "Oracle/CRUD-oracle.html")

def measure_resources(func, operation_name, *args, **kwargs):
    start_time = time.time()
    process = psutil.Process(os.getpid())

    memory_usage_before = process.memory_full_info().uss / (1024 * 1024)  # MB
    cpu_percent_before = psutil.cpu_percent(interval=None)

    memory_usage_data = []
    def memory_monitor():
        while getattr(memory_monitor, "do_monitor", True):
            memory_usage_data.append(process.memory_full_info().uss / (1024 * 1024))  # MB
            time.sleep(0.1)

    memory_monitor.do_monitor = True
    memory_thread = threading.Thread(target=memory_monitor)
    memory_thread.start()

    result = func(*args, **kwargs)

    memory_monitor.do_monitor = False
    memory_thread.join()

    memory_usage_after = process.memory_full_info().uss / (1024 * 1024)  
    cpu_percent_after = psutil.cpu_percent(interval=None)
    end_time = time.time()

    execution_time = (end_time - start_time) * 1000  # ms
    memory_usage = max(memory_usage_data) - memory_usage_before if memory_usage_data else 0.0  # Maksymalne zużycie
    avg_cpu_usage = (cpu_percent_before + cpu_percent_after) / 2  # Średnie zużycie CPU

    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'Results_csv'))
    os.makedirs(base_dir, exist_ok=True)
    csv_path = os.path.join(base_dir, f"{operation_name}.csv")

    report = f"Czas wykonania (ms);Średnie zużycie CPU (%);Maksymalne zużycie RAM (MB)\n{execution_time:.4f};{avg_cpu_usage:.4f};{memory_usage:.4f}\n"
    with open(csv_path, "w", encoding="utf-8") as file:
        file.write(report)

    print(f"Wyniki zapisane do: {csv_path}")

    return result, execution_time, avg_cpu_usage, memory_usage

def delete_data_mssql(request):
    def delete_data():
        ProduktMSSQL.objects.all().delete()
        PracownikMSSQL.objects.all().delete()
        StanowiskoMSSQL.objects.all().delete()
        SprzedazMSSQL.objects.all().delete()

    result, execution_time, avg_cpu_usage, memory_usage = measure_resources(delete_data, "delete_data_mssql")
    messages.success(request, mark_safe(
        f"Dane zostały usunięte z bazy danych MSSQL.<br>"
        f"Czas wykonania: {execution_time:.3f} ms.<br>"
        f"Średnie zużycie CPU: {avg_cpu_usage:.4f} %<br>"
        f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
    ))
    return redirect('CRUDmssql')

def update_data_mssql(request):
    def update_data():
        SprzedazMSSQL.objects.filter(data_sprzedazy__year=2024).update(data_sprzedazy="2024-12-31 21:59:59")

    result, execution_time, avg_cpu_usage, memory_usage = measure_resources(update_data, "update_data_mssql")
    messages.success(request, mark_safe(
        f"Dane zostały zaktualizowane w bazie danych MSSQL.<br>"
        f"Czas wykonania: {execution_time:.3f} ms.<br>"
        f"Średnie zużycie CPU: {avg_cpu_usage:.4f} %<br>"
        f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
    ))
    return redirect('CRUDmssql')

def select_data_mssql(request):
    def select_data():
        return SprzedazMSSQL.objects.select_related('id_pracownika__id_stanowiska', 'id_produktu').all()[:10]

    result, execution_time, avg_cpu_usage, memory_usage = measure_resources(select_data, "select_data_mssql")
    table_html = '<table><thead><tr><th>ID</th><th>Imię</th><th>Nazwisko</th><th>Stanowisko</th><th>Data sprzedaży</th><th>Produkt</th></tr></thead><tbody>'
    for s in result:
        table_html += f'<tr><td>{s.id}</td><td>{s.id_pracownika.imie}</td><td>{s.id_pracownika.nazwisko}</td><td>{s.id_pracownika.id_stanowiska.stanowisko}</td><td>{s.data_sprzedazy}</td><td>{s.id_produktu.nazwa}</td></tr>'
    table_html += '</tbody></table>'
    messages.success(request, mark_safe(
        f"{table_html}<br>Dane zostały odczytane z bazy danych MSSQL.<br>"
        f"Czas wykonania: {execution_time:.3f} ms.<br>"
        f"Średnie zużycie CPU: {avg_cpu_usage:.4f} %<br>"
        f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
    ))
    return redirect('CRUDmssql')


def create_table_mssql(request):
    def create_table():
            with connections['mssql'].cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE produkty (
                        id INT IDENTITY (1, 1) PRIMARY KEY,
                        nazwa NVARCHAR (255) NOT NULL,
                        cena DECIMAL(10, 2) NOT NULL,
                        opis NVARCHAR (255) NULL
                    );

                    CREATE TABLE stanowisko (
                        id INT IDENTITY (1, 1) PRIMARY KEY,
                        stanowisko NVARCHAR (100) NOT NULL,
                        opis NVARCHAR (255) NULL
                    );

                    CREATE TABLE pracownicy (
                        id INT IDENTITY (1, 1) PRIMARY KEY,
                        imie NVARCHAR (100) NOT NULL,
                        nazwisko NVARCHAR (100) NOT NULL,
                        id_stanowiska INT NOT NULL,
                        FOREIGN KEY (id_stanowiska) REFERENCES stanowisko (id)
                    );

                    CREATE TABLE sprzedaz (
                        id INT IDENTITY (1, 1) PRIMARY KEY,
                        id_pracownika INT,
                        id_produktu INT,
                        data_sprzedazy DATETIME NOT NULL,
                        FOREIGN KEY (id_pracownika) REFERENCES pracownicy (id) ON DELETE SET NULL,
                        FOREIGN KEY (id_produktu) REFERENCES produkty (id) ON DELETE CASCADE
                    );
                                    """)
                
    result, execution_time, avg_cpu_usage, memory_usage = measure_resources(create_table, "create_table_mssql")
    messages.success(request, mark_safe(
        f"Tabele zostały utworzone w bazie danych MSSQL.<br>"
        f"Czas wykonania: {execution_time:.3f} ms.<br>"
        f"Średnie zużycie CPU: {avg_cpu_usage:.4f} %<br>"
        f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
    ))
    return redirect('CRUDmssql')

def delete_table_mssql(request):
    def delete_table():
        with connections['mssql'].cursor() as cursor:
            # Usuwanie kluczy obcych
            cursor.execute("""
                IF EXISTS (SELECT 1 FROM sys.foreign_keys WHERE name = 'FK_pracownicy_stanowisko')
                ALTER TABLE pracownicy DROP CONSTRAINT FK_pracownicy_stanowisko
            """)
            cursor.execute("""
                IF EXISTS (SELECT 1 FROM sys.foreign_keys WHERE name = 'FK_sprzedaz_pracownicy')
                ALTER TABLE sprzedaz DROP CONSTRAINT FK_sprzedaz_pracownicy
            """)
            cursor.execute("""
                IF EXISTS (SELECT 1 FROM sys.foreign_keys WHERE name = 'FK_sprzedaz_produkty')
                ALTER TABLE sprzedaz DROP CONSTRAINT FK_sprzedaz_produkty
            """)

            # Usuwanie tabel w odpowiedniej kolejności
            cursor.execute("DROP TABLE IF EXISTS sprzedaz")
            cursor.execute("DROP TABLE IF EXISTS pracownicy")
            cursor.execute("DROP TABLE IF EXISTS stanowisko")
            cursor.execute("DROP TABLE IF EXISTS produkty")

    result, execution_time, avg_cpu_usage, memory_usage = measure_resources(delete_table, "delete_table_mssql")
    messages.success(request, mark_safe(
        f"Tabele zostały usunięte z bazy danych MSSQL.<br>"
        f"Czas wykonania: {execution_time:.3f} ms.<br>"
        f"Średnie zużycie CPU: {avg_cpu_usage:.4f} %<br>"
        f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
    ))
    return redirect('CRUDmssql')


def add_data_mssql(request):
    def add_data():
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'Baza_Danych'))

        produkty_csv = os.path.join(base_dir, 'dane_produkty.csv')
        with open(produkty_csv, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                ProduktMSSQL.objects.create(
                    nazwa=row['nazwa'],
                    cena=float(row['cena']),
                    opis=row['opis']
                )

       
        stanowisko_csv = os.path.join(base_dir, 'dane_stanowisko.csv')
        with open(stanowisko_csv, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                StanowiskoMSSQL.objects.get_or_create(
                    stanowisko=row['stanowisko'],
                    opis=row['opis']
                )

        pracownicy_csv = os.path.join(base_dir, 'dane_pracownicy.csv')
        with open(pracownicy_csv, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    stanowisko = StanowiskoMSSQL.objects.get(id=row['id_stanowiska'])
                    PracownikMSSQL.objects.create(
                        imie=row['imie'],
                        nazwisko=row['nazwisko'],
                        id_stanowiska=stanowisko
                    )
                except StanowiskoMSSQL.DoesNotExist:
                    print(f"Stanowisko o id {row['id_stanowiska']} nie istnieje. Pomijam ten rekord.")

        sprzedaz_csv = os.path.join(base_dir, 'dane_sprzedaz.csv')
        with open(sprzedaz_csv, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    pracownik = PracownikMSSQL.objects.get(id=row['id_pracownika'])
                    produkt = ProduktMSSQL.objects.get(id=row['id_produktu'])
                    SprzedazMSSQL.objects.create(
                        id_pracownika=pracownik,
                        id_produktu=produkt,
                        data_sprzedazy=row['data_sprzedazy']
                    )
                except PracownikMSSQL.DoesNotExist:
                    print(f"Pracownik o id {row['id_pracownika']} nie istnieje. Pomijam ten rekord.")
                except ProduktMSSQL.DoesNotExist:
                    print(f"Produkt o id {row['id_produktu']} nie istnieje. Pomijam ten rekord.")

    result, execution_time, avg_cpu_usage, memory_usage = measure_resources(add_data, "add_data_mssql")
    messages.success(request, mark_safe(
        f"Dane zostały załadowane z plików CSV do bazy danych MSSQL.<br>"
        f"Czas wykonania: {execution_time:.3f} ms.<br>"
        f"Średnie zużycie CPU: {avg_cpu_usage:.4f} %<br>"
        f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
    ))
    return redirect('CRUDmssql')

def SQLInjectionmssql_test(request):
    if request.method == "POST":
        user_input = request.POST.get("query", "")
        connection = connections['mssql']
        try:
            with connection.cursor() as cursor:
                cursor.execute(f"SELECT * FROM produkty WHERE nazwa LIKE '%{user_input}%'")
                wyniki = cursor.fetchall()
                table_html = '<table><thead><tr><th>ID</th><th>Nazwa</th><th>Cena</th><th>Opis</th></tr></thead><tbody>'
                for wynik in wyniki:
                    table_html += f'<tr><td>{wynik[0]}</td><td>{wynik[1]}</td><td>{wynik[2]}</td><td>{wynik[3]}</td></tr>'
                table_html += '</tbody></table>'
                messages.success(request, mark_safe(table_html))
        except Exception as e:
            messages.error(request, f"Błąd SQL Injection: {str(e)}")

    return redirect('SQLInjectionmssql')


def transaction_atomic_mssql(request):
    def perform_transaction():
        try:
            with transaction.atomic():
                ProduktMSSQL.objects.create(nazwa="Produkt Atomic", cena=100.00, opis="Opis Atomic")
                ProduktMSSQL.objects.filter(nazwa="Produkt Atomic").update(cena=150.00)
        except Exception as e:
            messages.error(request, f"Wystąpił błąd podczas transakcji: {str(e)}")
            raise
    result, execution_time, cpu_usage, memory_usage = measure_resources(perform_transaction, "transaction_atomic_mssql")
    messages.success(request, mark_safe(
        f"Transakcja Atomic MSSQL zakończona.<br>"
        f"Czas wykonania: {execution_time:.3f} ms.<br>"
        f"Średnie zużycie CPU: {cpu_usage:.4f} %<br>"
        f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
    ))
    return redirect('Transactionmssql')

def transaction_autocommit_mssql(request):
    def perform_transaction():
        try:
            transaction.set_autocommit(False, using='mssql')

            ProduktMSSQL.objects.create(nazwa="Produkt Autocommit", cena=200.00, opis="Opis Autocommit")
            ProduktMSSQL.objects.filter(nazwa="Produkt Autocommit").update(cena=250.00)

            transaction.commit(using='mssql')
        except Exception as e:
            transaction.rollback(using='mssql')
            raise e
        finally:
            transaction.set_autocommit(True, using='mssql')

    try:
        result, execution_time, cpu_usage, memory_usage = measure_resources(perform_transaction, "transaction_autocommit_mssql")
        messages.success(request, mark_safe(
            f"Transakcja Autocommit MSSQL zakończona.<br>"
            f"Czas wykonania: {execution_time:.3f} ms.<br>"
            f"Średnie zużycie CPU: {cpu_usage:.4f} %<br>"
            f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
        ))
    except Exception as e:
        messages.error(request, f"Wystąpił błąd podczas transakcji: {str(e)}")
        return redirect('Transactionmssql')

    return redirect('Transactionmssql')

def transaction_commit_rollback_mssql(request):
    def perform_transaction():
        try:
            transaction.set_autocommit(False, using='mssql')

            ProduktMSSQL.objects.create(nazwa="Produkt Commit", cena=300.00, opis="Opis Commit")
            ProduktMSSQL.objects.filter(nazwa="Produkt Commit").update(cena=350.00)

            transaction.commit(using='mssql')
        except Exception as e:
            transaction.rollback(using='mssql')
            raise e
        finally:
            transaction.set_autocommit(True, using='mssql')

    try:
        result, execution_time, cpu_usage, memory_usage = measure_resources(perform_transaction, "transaction_commit_rollback_mssql")
        messages.success(request, mark_safe(
            f"Transakcja Commit/Rollback MSSQL zakończona.<br>"
            f"Czas wykonania: {execution_time:.3f} ms.<br>"
            f"Średnie zużycie CPU: {cpu_usage:.4f} %<br>"
            f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
        ))
    except Exception as e:
        messages.error(request, f"Wystąpił błąd podczas transakcji: {str(e)}")
        return redirect('Transactionmssql')

    return redirect('Transactionmssql')


def transaction_savepoint_mssql(request):
    def perform_transaction():
        with transaction.atomic():
            savepoint = transaction.savepoint()
            try:
                ProduktMSSQL.objects.create(nazwa="Produkt Savepoint", cena=400.00, opis="Opis Savepoint")
                ProduktMSSQL.objects.filter(nazwa="Produkt Savepoint").update(cena=450.00)
                transaction.savepoint_commit(savepoint)
            except Exception:
                transaction.savepoint_rollback(savepoint)

    result, execution_time, cpu_usage, memory_usage = measure_resources(perform_transaction, "transaction_savepoint_mssql")
    messages.success(request, mark_safe(
        f"Transakcja Savepoint MSSQL zakończona.<br>"
        f"Czas wykonania: {execution_time:.3f} ms.<br>"
        f"Średnie zużycie CPU: {cpu_usage:.4f} %<br>"
        f"Maksymalne zużycie RAM: {memory_usage:.4f} MB"
    ))
    return redirect('Transactionmssql')


def database_scalability_test_mssql(request):
    operation = request.GET.get("operation")
    
    if operation == "insert":
        num_records = int(request.GET.get("num", 1000))
        produkty = list(ProduktMSSQL.objects.all().values_list('id', flat=True))
        pracownicy = list(PracownikMSSQL.objects.all().values_list('id', flat=True))

        if not produkty or not pracownicy:
            return JsonResponse({"error": "Najpierw dodaj produkty i pracowników"}, status=400)

        def insert_data():
            sprzedaz_bulk = [
                SprzedazMSSQL(
                    id_pracownika_id=random.choice(pracownicy),
                    id_produktu_id=random.choice(produkty),
                    data_sprzedazy=Faker.date_time_this_decade()
                )
                for _ in range(num_records)
            ]
            SprzedazMSSQL.objects.bulk_create(sprzedaz_bulk)

        insert_data()

        return JsonResponse({
            "message": f"Dodano {num_records} rekordów sprzedaży"
        })

    elif operation == "query":
        def fetch_summary():
            return (
                SprzedazMSSQL.objects
                .values('id_pracownika__imie', 'id_pracownika__nazwisko')
                .annotate(
                    total_sales=Count('id'),
                    total_revenue=Sum('id_produktu__cena')
                )
                .order_by('-total_sales')[:1000]  
            )

        result = fetch_summary()

        return JsonResponse({
            "data": list(result)
        })

    else:
        return JsonResponse({"error": "Nieznana operacja. Użyj 'operation=insert' lub 'operation=query'."}, status=400)