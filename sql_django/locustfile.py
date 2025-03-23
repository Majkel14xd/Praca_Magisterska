from locust import HttpUser, task, between
import random
import time
import psutil
import os
import csv

class DatabaseTestUser(HttpUser):
    wait_time = between(1, 3)  # Oczekiwanie między żądaniami

    def measure_resources(self, func, *args, **kwargs):
        start_time = time.time()
        process = psutil.Process()
        start_cpu = psutil.cpu_percent(interval=None)
        start_memory = process.memory_info().rss / (1024 * 1024)  # MB

        func(*args, **kwargs)  # Wykonaj funkcję

        end_time = time.time()
        end_cpu = psutil.cpu_percent(interval=None)
        end_memory = process.memory_info().rss / (1024 * 1024)  # MB

        execution_time = (end_time - start_time) * 1000  # ms
        avg_cpu_usage = (start_cpu + end_cpu) / 2
        memory_usage = end_memory - start_memory

        print(f"Czas wykonania: {execution_time:.3f} ms, CPU: {avg_cpu_usage:.2f}%, RAM: {memory_usage:.2f} MB")

        # Zapis wyników do pliku CSV
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
        os.makedirs(base_dir, exist_ok=True)
        csv_path = os.path.join(base_dir, sel + ".csv")
        file_exists = os.path.isfile(csv_path)
        with open(csv_path, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            if not file_exists:
                # Zapisz nagłówki, jeśli plik nie istnieje
                writer.writerow(["Czas wykonania (ms)", "Średnie zużycie CPU (%)", "Zużycie RAM (MB)"])
            writer.writerow([f"{execution_time:.3f}", f"{avg_cpu_usage:.2f}", f"{memory_usage:.2f}"])

    @task(2)  # 2x częściej niż query
    def test_insert_data_mssql(self):
        num_records = random.choice([100, 500, 1000])  # Różna liczba rekordów
        self.measure_resources(self.client.get, f"/api/database_scalability_test_mssql/?operation=insert&num={num_records}")
        

    @task(1)
    def test_query_data_mssql(self):
        self.measure_resources(self.client.get, "/api/database_scalability_test_mssql/?operation=query")
       