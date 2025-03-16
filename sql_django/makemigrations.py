import threading
import time
import psutil
import os
import subprocess

def monitor_memory_usage(process, interval=0.1):
    memory_usage = []
    while getattr(monitor_memory_usage, "do_monitor", True):
        memory_usage.append(process.memory_full_info().uss / (1024 * 1024))  # Unikalnie przypisana pamięć w MB
        time.sleep(interval)
    return memory_usage

def run_makemigrations(database):
    try:
        result = subprocess.run(
            ["python", "manage.py", "makemigrations", database],
            capture_output=True, text=True, check=True
        )
        output = result.stdout.strip()
        errors = result.stderr.strip() if result.stderr else "Brak błędów."
    except subprocess.CalledProcessError as e:
        output = ""
        errors = f"Błąd: {e.stderr.strip()}"

    print(f"\n=== Wynik migracji dla {database} ===")
    print(f"Output:\n{output}" if output else "Brak outputu.")
    print(f"Errors:\n{errors}" if errors else "Brak błędów.")
    return output, errors

def measure_resources(database):
    print(f"\nRozpoczynanie pomiaru zasobów i tworzenia migracji dla {database}...")

    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
    os.makedirs(base_dir, exist_ok=True)  # Upewnij się, że folder istnieje
    txt_path = os.path.join(base_dir, f'makemigrations-{database}.csv')

    start_time = time.time()

    # Początkowe zużycie pamięci (MB)
    process = psutil.Process(os.getpid())
    memory_usage_before = process.memory_full_info().uss / (1024 * 1024)  # MB
    cpu_percent_before = psutil.cpu_percent(interval=None)

    # Uruchomienie monitorowania pamięci w tle
    memory_usage_data = []
    def memory_monitor():
        while getattr(monitor_memory_usage, "do_monitor", True):
            memory_usage_data.append(process.memory_full_info().uss / (1024 * 1024))
            time.sleep(0.1)
    
    monitor_memory_usage.do_monitor = True
    memory_thread = threading.Thread(target=memory_monitor)
    memory_thread.start()

    # Uruchomienie migracji
    run_makemigrations(database)

    # Zakończenie monitorowania pamięci
    monitor_memory_usage.do_monitor = False
    memory_thread.join()

    # Końcowe zużycie CPU i pamięci (MB)
    memory_usage_after = process.memory_full_info().uss / (1024 * 1024)  # MB
    cpu_percent_after = psutil.cpu_percent(interval=None)
    end_time = time.time()

    # Obliczenia
    execution_time = (end_time - start_time) * 1000  # ms
    memory_usage = max(memory_usage_data) - memory_usage_before if memory_usage_data else 0.0  # Maksymalne zużycie
    avg_cpu_usage = (cpu_percent_before + cpu_percent_after) / 2  # Średnie zużycie CPU

    print(f"\n=== Statystyki dla {database} ===")
    print(f"Czas wykonania: {execution_time:.4f} ms")
    print(f"Średnie zużycie CPU: {avg_cpu_usage:.4f} %")
    print(f"Maksymalna zmiana zużycia RAM: {memory_usage:.4f} MB")

    # Zapis wyników do pliku
    report = f"Czas wykonania (ms);Średnie zużycie CPU (%);Maksymalne zużycie RAM (MB)\n{execution_time:.4f};{avg_cpu_usage:.4f};{memory_usage:.4f}\n"
    with open(txt_path, "w", encoding="utf-8") as file:
        file.write(report)

    print(f"Wyniki zapisane do: {txt_path}")

def makemigrations_mssql():
    measure_resources("MSSQL")

def makemigrations_mysql():
    measure_resources("MySQL")

def makemigrations_oracle():
    measure_resources("Oracle")

if __name__ == "__main__":
    makemigrations_mssql()
    makemigrations_mysql()
    makemigrations_oracle()