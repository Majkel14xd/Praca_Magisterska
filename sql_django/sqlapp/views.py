from django.shortcuts import render, redirect
from django.db import connections
import os
import time
import psutil
from django.contrib import messages
from django.utils.safestring import mark_safe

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

def create_table_mssql(request):
    return execute_sql_file_mssql(request, 'mssql', 'Create_Table_MSSQL.sql', "Tabele zostały utworzone w bazie danych MSSQL.", 'CRUDmssql')

def delete_table_mssql(request):
    return execute_sql_file_mssql(request, 'mssql', 'Drop_Table_MSSQL.sql', "Tabele zostały usunięte z bazy danych MSSQL.", 'CRUDmssql')

def add_data_mssql(request):
    return execute_sql_file_mssql(request, 'mssql', 'Insert_Into_MSSQL.sql', "Dane zostały dodane do bazy danych MSSQL.", 'CRUDmssql')

def delete_data_mssql(request):
    return execute_sql_file_mssql(request, 'mssql', 'Delete_From_MSSQL.sql', "Dane zostały usunięte z bazy danych MSSQL.", 'CRUDmssql')

def update_data_mssql(request):
    return execute_sql_file_mssql(request, 'mssql', 'Update_Table_MSSQL.sql', "Dane zostały zakutalizowane w bazy danych MSSQL.", 'CRUDmssql')

def execute_sql_file_mssql(request, db_alias, sql_file_name, success_message, redirect_view):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sql_file_path = os.path.join(base_dir, '..', 'Baza_Danych', db_alias, sql_file_name)
    
    if not os.path.exists(sql_file_path):
        messages.error(request, f"Plik {sql_file_path} nie istnieje.")
        return redirect(redirect_view)
    
    try:
        start_time = time.time()
        process = psutil.Process(os.getpid())
        
        process.cpu_percent(interval=None)
        time.sleep(0.5)  
        cpu_percent_before = process.cpu_percent(interval=1)
        memory_usage_before = process.memory_info().rss / (1024 * 1024)

        with open(sql_file_path, 'r') as file:
            sql = file.read()
            print(f"Wykonywanie pliku SQL: {sql_file_path}")
            print(f"SQL zapytanie: {sql}")
        
        sql_commands = sql.split('GO')
        
        try:
            with connections[db_alias].cursor() as cursor:
                for command in sql_commands:
                    if command.strip():
                        print(f"Executing command: {command}")
                        cursor.execute(command)
                connections[db_alias].commit()
                print("SQL executed successfully")  
        except Exception as e:
            print(f"Błąd SQL: {str(e)}")
            if "Invalid object name" in str(e):
                messages.error(request, f"Błąd: Tabela nie istnieje. {str(e)}")
            else:
                messages.error(request, f"Błąd SQL: {str(e)}")
            return redirect(redirect_view)
            
        end_time = time.time()
        cpu_percent_after = process.cpu_percent(interval=1)
        memory_usage_after = process.memory_info().rss / (1024 * 1024)
        execution_time = (end_time - start_time) * 1000
        cpu_usage = abs(cpu_percent_after - cpu_percent_before)  
        memory_usage = memory_usage_after - memory_usage_before
        
        messages.success(request, f"{success_message}<br>Czas wykonania: {execution_time:.3f} ms.<br>Zużycie CPU: {cpu_usage:.4f}%<br>Zużycie RAM: {memory_usage:.4f} MB")
    except Exception as e:
        messages.error(request, f"Operacja nie powiodła się. Błąd: {str(e)}")
    
    return redirect(redirect_view)

def select_data_mssql(request):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sql_file_path = os.path.join(base_dir, '..', 'Baza_Danych', 'MSSQL', 'Select_Tables_MSSQL.sql')
    
    if not os.path.exists(sql_file_path):
        messages.error(request, f"Plik {sql_file_path} nie istnieje.")
        return redirect('CRUDmssql')
    
    try:
        start_time = time.time()
        process = psutil.Process(os.getpid())
        
        process.cpu_percent(interval=None)
        time.sleep(0.5)
        cpu_percent_before = process.cpu_percent(interval=1)
        memory_usage_before = process.memory_info().rss / (1024 * 1024)

        with open(sql_file_path, 'r') as file:
            sql = file.read()
        
        with connections['mssql'].cursor() as cursor:
            cursor.execute(sql)
            sales = cursor.fetchall()
            
        end_time = time.time()
        cpu_percent_after = process.cpu_percent(interval=1)
        memory_usage_after = process.memory_info().rss / (1024 * 1024)
        execution_time = (end_time - start_time) * 1000
        cpu_usage = abs(cpu_percent_after - cpu_percent_before)
        memory_usage = memory_usage_after - memory_usage_before

        table_html = '<table><thead><tr><th>ID</th><th>Imię</th><th>Nazwisko</th><th>Stanowisko</th><th>Data sprzedaży</th><th>Produkt</th></tr></thead><tbody>'
        for sale in sales:
            table_html += f'<tr><td>{sale[0]}</td><td>{sale[1]}</td><td>{sale[2]}</td><td>{sale[3]}</td><td>{sale[4]}</td><td>{sale[5]}</td></tr>'
        table_html += '</tbody></table>'
        

        messages.success(request, mark_safe(f"{table_html}<br>Dane z zapytania odczytane<br>Czas wykonania: {execution_time:.3f} ms.<br>Zużycie CPU: {cpu_usage:.4f}%<br>Zużycie RAM: {memory_usage:.4f} MB"))
    except Exception as e:
        messages.error(request, f"Nie udało się pobrać danych sprzedaży. Błąd: {str(e)}")
    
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