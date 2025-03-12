import time
import psutil
import os
import subprocess

def run_makemigrations():
    try:
        result = subprocess.run(["python", "manage.py", "makemigrations", "ORACLE"], capture_output=True, text=True, check=True)
        output = result.stdout
        errors = result.stderr if result.stderr else "Brak błędów."
    except subprocess.CalledProcessError as e:
        output = ""
        errors = f"Błąd: {e.stderr}"
    return output, errors

def measure_resources():
    print("Rozpoczynanie pomiaru zasobów i tworzenia migracji...")
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Results_csv'))
    txt_path = os.path.join(base_dir, 'makemigrations-Oracle.csv')  
    start_time = time.time()
    process = psutil.Process(os.getpid())

 
    cpu_times_before = process.cpu_times()
    memory_usage_before = process.memory_info().rss / (1024 * 1024)

    output, errors = run_makemigrations()
    
    end_time = time.time()


    cpu_times_after = process.cpu_times()
    memory_usage_after = process.memory_info().rss / (1024 * 1024)

    execution_time = (end_time - start_time) * 1000  


    cpu_usage = (cpu_times_after.user - cpu_times_before.user) + (cpu_times_after.system - cpu_times_before.system)

    memory_usage = memory_usage_after - memory_usage_before

    print("Tworzenie migracji zakończone!\n")
    report = (
        f"Czas wykonania (ms);Zużycie CPU (s);Zużycie RAM (MB)\n"
        f"{execution_time:.4f};{cpu_usage:.4f};{memory_usage:.4f}\n"
    )

    print(f"\nWynik migracji:\n{output}\nBłędy:\n{errors}\n")
    print("Statystyki wydajności:")
    print(report)
    
    with open(txt_path, "w", encoding="utf-8") as file:
        file.write(report)

if __name__ == "__main__":
    measure_resources()
