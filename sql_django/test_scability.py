import subprocess
import os
import sys
import csv
from django.db import connections
import django
import csv
import oracledb
from dotenv import load_dotenv


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))  
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sql_django.settings') 
django.setup()
load_dotenv()
connection_db_oracle_as_sysadmin = oracledb.connect(user="c##admin", password=os.getenv('DATABASE_ORACLE_PASSWORD'),
                              host="localhost", port=1521, service_name="djangosql",mode=oracledb.AuthMode.SYSDBA)

def run_locust_mssql():
    command = [
        "locust",
        "-f", "locustfile_mssql.py", 
        "--host", "http://localhost:8000", 
        "-u", "100", 
        "-r", "2",   
        "--run-time", "5m",  
        "--headless"
    ]

    try:
        print("Uruchamianie Locusta...")
        subprocess.run(command, check=True)
        print("Testy zakończone.")
    except subprocess.CalledProcessError as e:
        print(f"Błąd podczas uruchamiania Locusta: {e}")
    except FileNotFoundError:
        print("Nie znaleziono Locusta. Upewnij się, że Locust jest zainstalowany i dostępny w PATH.")

def run_locust_mysql():
    command = [
        "locust",
        "-f", "locustfile_mysql.py", 
        "--host", "http://localhost:8000", 
        "-u", "100", 
        "-r", "2",   
        "--run-time", "5m",  
        "--headless"
    ]

    try:
        print("Uruchamianie Locusta...")
        subprocess.run(command, check=True)
        print("Testy zakończone.")
        with connections['default'].cursor() as cursor:
            cursor.execute("COMMIT;")
    except subprocess.CalledProcessError as e:
        print(f"Błąd podczas uruchamiania Locusta: {e}")
    except FileNotFoundError:
        print("Nie znaleziono Locusta. Upewnij się, że Locust jest zainstalowany i dostępny w PATH.")


def run_locust_oracle():
    command = [
        "locust",
        "-f", "locustfile_oracle.py", 
        "--host", "http://localhost:8000", 
        "-u", "100", 
        "-r", "2",   
        "--run-time", "5m",  
        "--headless"
    ]

    try:
        print("Uruchamianie Locusta...")
        subprocess.run(command, check=True)
        print("Testy zakończone.")
    except subprocess.CalledProcessError as e:
        print(f"Błąd podczas uruchamiania Locusta: {e}")
    except FileNotFoundError:
        print("Nie znaleziono Locusta. Upewnij się, że Locust jest zainstalowany i dostępny w PATH.")


def clear_csv_data():
        files_to_delete = [
            "database_scalability_test_mssql.csv",
            "database_scalability_test_oracle.csv",
            "database_scalability_test_mysql.csv",
            "database_scalability_test_mssql_avg.csv",
            "database_scalability_test_oracle_avg.csv",
            "database_scalability_test_mysql_avg.csv",
            "database_size_before_mssql.csv",
            "database_size_before_mysql.csv",
            "database_size_before_oracle.csv",
            "database_size_after_mssql.csv",
            "database_size_after_mysql.csv",
            "database_size_after_oracle.csv",
        ]
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
        for file_name in files_to_delete:
            file_path = os.path.join(base_dir,file_name)
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                    print(f"Usunięto plik: {file_name}")
                except Exception as e:
                    print(f"Nie udało się usunąć pliku {file_name}: {e}")
            else:
                print(f"Plik nie istnieje: {file_name}")

def get_database_size_mssql():
        query_mssql = """
        USE djangosql;
        EXEC sp_spaceused @updateusage = N'TRUE';
        """
        try:
            with connections['mssql'].cursor() as cursor:
                cursor.execute(query_mssql)
                
                if cursor.nextset() and cursor.nextset():
                    detailed_info = cursor.fetchone()
                    if detailed_info and len(detailed_info) > 1:
                        data_size_kb = detailed_info[1] 
                        data_size_mb = float(data_size_kb.split()[0]) / 1024
                        print(f"Rozmiar danych bazy oracle : {data_size_mb:.8f} MB")
                        return data_size_mb
                
                print("Nie znaleziono danych")
                return 0
        except Exception as e:
            print(f"Błąd podczas pomiaru rozmiaru danych: {e}")
            return 0
        
def get_database_size_mysql():
        query_mysql = """
        SELECT
            table_schema AS DatabaseName,
                SUM(data_length + index_length) / 1024 / 1024 AS SizeMB
        FROM information_schema.tables
        WHERE
            table_schema = 'djangosql'
        GROUP BY
            table_schema;
        """
        try:
            with connections['default'].cursor() as cursor:
                cursor.execute(query_mysql)
                result = cursor.fetchone()
                if result:
                        data_size_mb= result[1]  
                        print(f"Rozmiar danych bazy mysql: {data_size_mb:.8f} MB")
                        return data_size_mb
                print("Nie znaleziono danych")
                return 0
        except Exception as e:
            print(f"Błąd podczas pomiaru rozmiaru danych: {e}")
            return 0
        
def get_database_size_oracle():
        query_oracle = """
        SELECT owner AS SchemaName, 
            ROUND(SUM(bytes) / 1024 / 1024, 4) AS SizeMB 
        FROM dba_segments 
        WHERE owner = 'C##ADMIN' 
        GROUP BY owner
        """
        try:
            with connection_db_oracle_as_sysadmin.cursor() as cursor:
                cursor.execute(query_oracle)
                result = cursor.fetchone()
                if result:
                    data_size_mb = result[1] 
                    print(f"Rozmiar danych bazy mysql: {data_size_mb:.8f} MB") 
                    return data_size_mb
                else:
                    print("Nie znaleziono danych")
                    return 0
        except Exception as e:
            print(f"Błąd podczas pomiaru rozmiaru danych: {e}")
            return 0
            
def save_to_csv_size_database(value,database_name):
            base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
            os.makedirs(base_dir, exist_ok=True)
            csv_path = os.path.join(base_dir, f"database_size_{database_name}.csv")

            file_exists = os.path.isfile(csv_path)

            with open(csv_path, mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                if not file_exists:
                    writer.writerow(["Wartość (MB)"])
                writer.writerow([f"{value:.8f}"])
            print(f"Dane zapisane do pliku CSV: {csv_path}")

  def save_avg_scalability_to_csv(filename):
        import pandas as pd
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
        csv_path = os.path.join(base_dir, filename)
        if not os.path.exists(csv_path):
            print(f"Plik nie istnieje: {csv_path}")
            return
        df = pd.read_csv(csv_path, sep=';')
        avg_row = df.mean(numeric_only=True)
        avg_row = avg_row.round(4)
        avg_csv_path = csv_path.replace('.csv', 'c')
        with open(avg_csv_path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=';')
            writer.writerow(df.columns)
            writer.writerow(avg_row)
        print(f"Średnie zapisane do pliku: {avg_csv_path}")

if __name__ == "__main__":
    clear_csv_data()

    size_before_mssql = get_database_size_mssql()
    print(f"Rozmiar bazy danych mssql przed testem: {size_before_mssql:.8f} MB")
    save_to_csv_size_database(size_before_mssql,"before_mssql")
    
    size_before_mysql = get_database_size_mysql()
    print(f"Rozmiar bazy danych przed testem: {size_before_mysql:.8f} MB")
    save_to_csv_size_database(size_before_mysql,"before_mysql")

    size_before_oracle = get_database_size_oracle()
    print(f"Rozmiar bazy danych przed testem: {size_before_oracle:.8f} MB")
    save_to_csv_size_database(size_before_oracle,"before_oracle")

    print(f"Test skalownosci mssql")
    run_locust_mssql()

    print(f"Test skalownosci msyql")
    run_locust_mysql()

    print(f"Test skalownosci oracle")
    run_locust_oracle()

    size_after_mssql = get_database_size_mssql()
    print(f"Rozmiar bazy danych po teście: {size_after_mssql:.8f} MB")
    save_to_csv_size_database(size_after_mssql,"after_mssql")

    size_after_mysql = get_database_size_mysql()  
    print(f"Rozmiar bazy danych po teście: {size_after_mysql:.8f} MB")
    save_to_csv_size_database(size_after_mysql,"after_mysql")

    size_after_oracle = get_database_size_oracle()
    print(f"Rozmiar bazy danych po teście: {size_after_oracle:.8f} MB")
    save_to_csv_size_database(size_after_oracle,"after_oracle") 

    save_avg_scalability_to_csv("database_scalability_test_mssql.csv")
    save_avg_scalability_to_csv("database_scalability_test_mysql.csv")
    save_avg_scalability_to_csv("database_scalability_test_oracle.csv")