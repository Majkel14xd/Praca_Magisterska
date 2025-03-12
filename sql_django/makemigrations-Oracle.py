import time
import psutil
import os
import subprocess

def measure_makemigration():
    print("Rozpoczynanie tworzenia migracji...")
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
    txt_path = os.path.join(base_dir, 'makemigrations-Oracle.csv')  
    start_time = time.time()
    process = psutil.Process(os.getpid())

    cpu_percent_before = psutil.cpu_percent(interval=1)
    memory_usage_before = process.memory_info().rss / (1024 * 1024)

    try:
        result = subprocess.run(["python", "manage.py", "makemigrations", "Oracle"], capture_output=True, text=True, check=True)
        output = result.stdout
        errors = result.stderr if result.stderr else "Brak błędów."
    except subprocess.CalledProcessError as e:
        output = ""
        errors = f"Błąd: {e.stderr}"
    
    end_time = time.time()
    
    cpu_percent_after = psutil.cpu_percent(interval=1)
    memory_usage_after = process.memory_info().rss / (1024 * 1024)

    execution_time = (end_time - start_time) * 1000  
    cpu_usage = abs(cpu_percent_after - cpu_percent_before)  
    memory_usage = memory_usage_after - memory_usage_before

    report = (
        f"Tworzenie migracji zakończone!\n"
        f"Czas wykonania: {execution_time:.4f} ms\n"
        f"Zużycie CPU przez proces: {cpu_usage:.4f}%\n"
        f"Zużycie RAM przez proces: {memory_usage:.4f} MB\n"
    )
    print(
        f"\nWynik migracji:\n{output}\n"
        f"Błędy:\n{errors}\n"
    )
    
    print(report)
    
    with open(txt_path, "w", encoding="utf-8") as file:
        file.write(report)

if __name__ == "__main__":
    measure_makemigration()