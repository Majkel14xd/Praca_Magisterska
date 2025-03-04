from django.shortcuts import render, redirect
from django.db import connections
from django.http import HttpResponse
import os
import time
import psutil
from django.contrib import messages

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

def CRUDoracle(request):
    return render(request, "Oracle/CRUD-oracle.html")

def SQLInjectionoracle(request):
    return render(request, "Oracle/SQL_Injection-oracle.html")

def Transactionoracle(request):
    return render(request, "Oracle/Transaction-oracle.html")

def create_table_mssql(request):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sql_file_path = os.path.join(base_dir, '..', 'Baza_Danych', 'MSSQL', 'Create_Table_MSSQL.sql')
    if not os.path.exists(sql_file_path):
        messages.error(request, f"Plik {sql_file_path} nie istnieje.")
        return redirect('CRUDmssql')
    
    try:
        start_time = time.time()
        process = psutil.Process(os.getpid())
        cpu_usage_before = process.cpu_percent(interval=None)
        memory_usage_before = process.memory_info().rss / (1024 * 1024)

        with open(sql_file_path, 'r') as file:
            sql = file.read()
        with connections['mssql'].cursor() as cursor:
            cursor.execute(sql)
        
        end_time = time.time()
        cpu_usage_after = process.cpu_percent(interval=1.0)
        memory_usage_after = process.memory_info().rss / (1024 * 1024)
        execution_time = end_time - start_time
        cpu_usage = cpu_usage_after - cpu_usage_before
        memory_usage = memory_usage_after - memory_usage_before

        messages.success(request, f"Tabele zostały utworzone w bazie danych MSSQL.<br>Czas wykonania: {execution_time:.2f} sekund.<br>Zużycie CPU przez proces: {cpu_usage:.2f}%<br>Zużycie RAM przez proces: {memory_usage:.2f} MB")
    except Exception as e:
        messages.error(request, f"Nie udało się utworzyć tabel w bazie danych MSSQL. Błąd: {str(e)}")

    return redirect('CRUDmssql')

def delete_table_mssql(request):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sql_file_path = os.path.join(base_dir, '..', 'Baza_Danych', 'MSSQL', 'Delete_Table_MSSQL.sql')
    if not os.path.exists(sql_file_path):
        messages.error(request, f"Plik {sql_file_path} nie istnieje.")
        return redirect('CRUDmssql')
    
    try:
        start_time = time.time()
        process = psutil.Process(os.getpid())
        cpu_usage_before = process.cpu_percent(interval=None)
        memory_usage_before = process.memory_info().rss / (1024 * 1024)

        with open(sql_file_path, 'r') as file:
            sql = file.read()
        with connections['mssql'].cursor() as cursor:
            cursor.execute(sql)
        
        end_time = time.time()
        cpu_usage_after = process.cpu_percent(interval=1.0)
        memory_usage_after = process.memory_info().rss / (1024 * 1024)
        execution_time = end_time - start_time
        cpu_usage = cpu_usage_after - cpu_usage_before
        memory_usage = memory_usage_after - memory_usage_before

        messages.success(request, f"Tabele zostały usunięte z bazy danych MSSQL.<br>Czas wykonania: {execution_time:.2f} sekund.<br>Zużycie CPU przez proces: {cpu_usage:.2f}%<br>Zużycie RAM przez proces: {memory_usage:.2f} MB")
    except Exception as e:
        if 'does not exist' in str(e):
            messages.error(request, "Tabele' nie istnieją w bazie danych MSSQL.")
        else:
            messages.error(request, f"Nie udało się usunąć tabeli z bazy danych MSSQL. Błąd: {str(e)}")

    return redirect('CRUDmssql')


def add_data_mssql(request):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sql_file_path = os.path.join(base_dir, '..', 'Baza_Danych', 'MSSQL', 'Insert_Into_MSSQL.sql')
    if not os.path.exists(sql_file_path):
        messages.error(request, f"Plik {sql_file_path} nie istnieje.")
        return redirect('CRUDmssql')
    
    try:
        start_time = time.time()
        process = psutil.Process(os.getpid())
        cpu_usage_before = process.cpu_percent(interval=None)
        memory_usage_before = process.memory_info().rss / (1024 * 1024)

        with open(sql_file_path, 'r') as file:
            sql = file.read()
        with connections['mssql'].cursor() as cursor:
            cursor.execute(sql)
        
        end_time = time.time()
        cpu_usage_after = process.cpu_percent(interval=1.0)
        memory_usage_after = process.memory_info().rss / (1024 * 1024)
        execution_time = end_time - start_time
        cpu_usage = cpu_usage_after - cpu_usage_before
        memory_usage = memory_usage_after - memory_usage_before

        messages.success(request, f"Dane zostały dodane do bazy danych MSSQL.<br>Czas wykonania: {execution_time:.2f} sekund.<br>Zużycie CPU przez proces: {cpu_usage:.2f}%<br>Zużycie RAM przez proces: {memory_usage:.2f} MB")
    except Exception as e:
        if 'does not exist' in str(e):
            messages.error(request, "Tabele' nie istnieją w bazie danych MSSQL.")
        else:
            messages.error(request, f"Nie udało sie doddać danych do bazy danych MSSQL. Błąd: {str(e)}")
    return redirect('CRUDmssql')