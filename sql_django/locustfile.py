from locust import HttpUser, task, between
import random
import time
import psutil
import os
import sys
import csv
import threading
from django.db import connections
import django
import csv
import oracledb
import os
from dotenv import load_dotenv

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))  
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sql_django.settings') 
django.setup()
load_dotenv()
connection_db_oracle_as_sysadmin = oracledb.connect(user="c##ADMIn", password=os.getenv("DATABASE_ORACLE_PASSWORD"),
                              host="localhost", port=1521, service_name="djangosql",mode=oracledb.AuthMode.SYSDBA)

class DatabasesScabilityTest(HttpUser):
    wait_time = between(1, 5)
    def on_start(self):
        self.clear_csv_data()

        self.size_before_mssql = self.get_database_size_mssql()
        print(f"Rozmiar bazy danych mssql przed testem: {self.size_before_mssql:.4f} MB")
        self.save_to_csv_size_database(self.size_before_mssql,"before_mssql")

        self.size_before_mysql = self.get_database_size_mysql()
        print(f"Rozmiar bazy danych przed testem: {self.size_before_mysql:.4f} MB")
        self.save_to_csv_size_database(self.size_before_mysql,"before_mysql")

        self.size_before_oracle = self.get_database_size_oracle()
        print(f"Rozmiar bazy danych przed testem: {self.size_before_oracle:.4f} MB")
        self.save_to_csv_size_database(self.size_before_oracle,"before_oracle")

    def on_stop(self):

        self.size_after_mssql = self.get_database_size_mssql()
        print(f"Rozmiar bazy danych po teście: {self.size_after_mssql:.4f} MB")
        self.save_to_csv_size_database(self.size_after_mssql,"after_mssql")

        self.size_after_mysql = self.get_database_size_mysql()
        print(f"Rozmiar bazy danych po teście: {self.size_after_mysql:.4f} MB")
        self.save_to_csv_size_database(self.size_after_mysql,"after_mysql")

        self.size_after_oracle = self.get_database_size_oracle()
        print(f"Rozmiar bazy danych po teście: {self.size_after_oracle:.4f} MB")
        self.save_to_csv_size_database(self.size_after_oracle,"after_oracle")

    def clear_csv_data(self):
        files_to_delete = [
            "database_scalability_test_mssql.csv",
            "database_scalability_test_mysql.csv",
            "database_size_before_oracle.csv",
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

    def get_database_size_mssql(self):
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
                        print(f"Rozmiar danych bazy oracle : {data_size_mb:.4f} MB")
                        return data_size_mb
                
                print("Nie znaleziono danych")
                return 0
        except Exception as e:
            print(f"Błąd podczas pomiaru rozmiaru danych: {e}")
            return 0
        
    def get_database_size_mysql(self):
        query_mysql = """
            SELECT
                table_schema AS DatabaseName,
                ROUND(
                    SUM(data_length + index_length) / 1024 / 1024,
                    2
                ) AS SizeMB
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
                        print(f"Rozmiar danych bazy mysql: {data_size_mb:.4f} MB")
                        return data_size_mb
                print("Nie znaleziono danych")
                return 0
        except Exception as e:
            print(f"Błąd podczas pomiaru rozmiaru danych: {e}")
            return 0
        
    def get_database_size_oracle(self):
        query_oracle = """
        SELECT owner AS SchemaName, 
            ROUND(SUM(bytes) / 1024 / 1024, 2) AS SizeMB 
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
                    print(f"Rozmiar danych bazy mysql: {data_size_mb:.4f} MB") 
                    return data_size_mb
                else:
                    print("Nie znaleziono danych")
                    return 0
        except Exception as e:
            print(f"Błąd podczas pomiaru rozmiaru danych: {e}")
            return 0
            
    def save_to_csv_size_database(self, value,database_name):
            base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
            os.makedirs(base_dir, exist_ok=True)
            csv_path = os.path.join(base_dir, f"database_size_{database_name}.csv")

            file_exists = os.path.isfile(csv_path)

            with open(csv_path, mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                if not file_exists:
                    writer.writerow(["Wartość (MB)"])
                writer.writerow([f"{value:.4f}"])
            print(f"Dane zapisane do pliku CSV: {csv_path}")
    
    def database_scalability_test_measure_resources(self, func, func_name, *args, **kwargs):
        start_time = time.time()
        process = psutil.Process(os.getpid())

        memory_usage_before = process.memory_full_info().uss / (1024 * 1024)
        cpu_percent_before = psutil.cpu_percent(interval=None)

        memory_usage_data = []
        def memory_monitor():
            while getattr(memory_monitor, "do_monitor", True):
                memory_usage_data.append(process.memory_full_info().uss / (1024 * 1024))
                time.sleep(0.1)

        memory_monitor.do_monitor = True
        memory_thread = threading.Thread(target=memory_monitor)
        memory_thread.start()

        func(*args, **kwargs)

        memory_monitor.do_monitor = False
        memory_thread.join()

        memory_usage_after = process.memory_full_info().uss / (1024 * 1024)
        cpu_percent_after = psutil.cpu_percent(interval=None)
        end_time = time.time()

        execution_time = (end_time - start_time) * 1000
        memory_usage = max(memory_usage_data) - memory_usage_before if memory_usage_data else 0.0
        avg_cpu_usage = (cpu_percent_before + cpu_percent_after) / 2

        print(f"Czas wykonania: {execution_time:.4f} ms; CPU: {avg_cpu_usage:.4f}%; RAM: {memory_usage:.4f} MB")

        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
        os.makedirs(base_dir, exist_ok=True)
        csv_path = os.path.join(base_dir, func_name + ".csv")

        file_exists = os.path.isfile(csv_path)

        with open(csv_path, mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file,delimiter=';')
                if not file_exists:
                    writer.writerow(["Czas wykonania (ms)", "Średnie zużycie CPU (%)", "Maksymalne zużycie RAM (MB)"])
                writer.writerow([f"{execution_time:.4f}", f"{avg_cpu_usage:.4f}", f"{memory_usage:.4f}"])
        print(f"Wyniki zapisane do: {csv_path}")

    @task(1)
    def database_scalability_test_mssql(self):
        size_before = self.get_database_size_mssql()
        print(f"Rozmiar bazy danych przed testem: {size_before:.4f} MB")
        self.database_scalability_test_measure_resources(
            self.client.get,
            "database_scalability_test_mssql",
            f"/api/database_scalability_test_mssql/?operation=insert&num=10000"
        )
        self.database_scalability_test_measure_resources(
            self.client.get,
            "database_scalability_test_mssql",
            "/api/database_scalability_test_mssql/?operation=query"
        )

    @task(2)
    def database_scalability_test_mysql(self):
        size_before = self.get_database_size_mysql()
        print(f"Rozmiar bazy danych przed testem: {size_before:.4f} MB")
        self.database_scalability_test_measure_resources(
            self.client.get,
            "database_scalability_test_mysql",
            f"/api/database_scalability_test_mysql/?operation=insert&num=10000"
        )
        self.database_scalability_test_measure_resources(
            self.client.get,
            "database_scalability_test_mysql",
            "/api/database_scalability_test_mysql/?operation=query"
        )

    @task(3)
    def database_scalability_test_oracle(self):
        size_before = self.get_database_size_oracle()
        print(f"Rozmiar bazy danych przed testem: {size_before:.4f} MB")
        self.database_scalability_test_measure_resources(
            self.client.get,
            "database_scalability_test_oracle",
            f"/api/database_scalability_test_oracle/?operation=insert&num=10000"
        )
        self.database_scalability_test_measure_resources(
            self.client.get,
            "database_scalability_test_oracle",
            "/api/database_scalability_test_oracle/?operation=query"
        )