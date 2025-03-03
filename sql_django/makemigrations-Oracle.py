import time
import psutil
import os
import subprocess

def measure_migration():
    print("Rozpoczynanie Tworzenie migracji ...")

    start_time = time.time()
    process = psutil.Process(os.getpid())
    cpu_usage_before = process.cpu_percent(interval=None)
    memory_usage_before = process.memory_info().rss / (1024 * 1024)

    try:
        result = subprocess.run(["python", "manage.py", "makemigrations","Oracle"], capture_output=True, text=True, check=True)
        print(result.stdout)  # Wyświetlenie outputu migracji
        if result.stderr:
            print("Błędy:", result.stderr)
    except subprocess.CalledProcessError as e:
        print(f"{e.stderr}")
        return

    end_time = time.time()
    cpu_usage_after = process.cpu_percent(interval=1.0)
    memory_usage_after = process.memory_info().rss / (1024 * 1024)

    execution_time = end_time - start_time
    cpu_usage = cpu_usage_after
    memory_usage = memory_usage_after - memory_usage_before

    print(f"\nTworzenie migracji  zakończona!")
    print(f"Czas wykonania: {execution_time:.2f} sekund")
    print(f"Zużycie CPU przez proces: {cpu_usage:.2f}%")
    print(f"Zużycie RAM przez proces: {memory_usage:.2f} MB")

if __name__ == "__main__":
    measure_migration()
