import time
import psutil
import os
import subprocess

def measure_migration():
    print("Rozpoczynanie migracji...")

    start_time = time.time()
    process = psutil.Process(os.getpid())

   
    cpu_percent_before = psutil.cpu_percent(interval=1)  
    memory_usage_before = process.memory_info().rss / (1024 * 1024)

    try:
        result = subprocess.run(["python", "manage.py", "migrate", "--database=mssql"], capture_output=True, text=True, check=True)
        print(result.stdout) 
        if result.stderr:
            print("Błędy:", result.stderr)
    except subprocess.CalledProcessError as e:
        print(f"Błąd: {e.stderr}")
        return

    end_time = time.time()

    # Pomiar CPU i pamięci po migracji
    cpu_percent_after = psutil.cpu_percent(interval=1)
    memory_usage_after = process.memory_info().rss / (1024 * 1024)

    execution_time = (end_time - start_time) * 1000  
    cpu_usage = abs(cpu_percent_after - cpu_percent_before)   
    memory_usage = memory_usage_after - memory_usage_before

    print(f"\nMigracja zakończona!")
    print(f"Czas wykonania: {execution_time:.4f} ms")
    print(f"Zużycie CPU przez proces: {cpu_usage:.4f}%")
    print(f"Zużycie RAM przez proces: {memory_usage:.4f} MB")

if __name__ == "__main__":
    measure_migration()
