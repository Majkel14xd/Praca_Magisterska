from locust import HttpUser, task, between
import time
import psutil
import sys
import csv
import threading
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))  
class DatabasesScabilityTest(HttpUser):
    wait_time = between(1, 5)
    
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