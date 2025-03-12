import time
import psutil
import os
import subprocess

def measure_makemigration():
    print("Rozpoczynanie tworzenia migracji...")

    # Utworzenie folderu Results_csv, jeśli nie istnieje
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
    os.makedirs(base_dir, exist_ok=True)  
    txt_path = os.path.join(base_dir, 'makemigrations-MSSQL.csv')  

    start_time = time.time()
    process = psutil.Process(os.getpid())

    # Pobranie zużycia CPU i RAM przed wykonaniem polecenia
    cpu_percent_before = process.cpu_percent(interval=None)  
    memory_usage_before = process.memory_info().rss / (1024 * 1024)

    try:
        result = subprocess.run(
            ["python", "manage.py", "makemigrations", "MSSQL"],
            capture_output=True, text=True, check=True
        )
        output = result.stdout.strip()
        errors = result.stderr.strip() if result.stderr else "Brak błędów."
    except subprocess.CalledProcessError as e:
        output = ""
        errors = f"Błąd: {e.output.strip()}"

    end_time = time.time()

    cpu_percent_after = process.cpu_percent(interval=None)  
    memory_usage_after = process.memory_info().rss / (1024 * 1024)

    execution_time = (end_time - start_time) * 1000  
    cpu_usage = cpu_percent_after - cpu_percent_before  
    memory_usage = memory_usage_after - memory_usage_before

    report = (
        f"Czas wykonania (ms);Zużycie CPU (%);Zużycie RAM (MB)\n"
        f"{execution_time:.4f};{cpu_usage:.4f};{memory_usage:.4f}\n"
    )

    print(f"\nWynik migracji:\n{output}\nBłędy:\n{errors}\n")
    print("Statystyki wydajności:")
    print(report)

    # Zapis do pliku CSV
    with open(txt_path, "w", encoding="utf-8") as file:
        file.write(report)

if __name__ == "__main__":
    measure_makemigration()
