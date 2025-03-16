import os

def clean_migrations(apps):
    for app in apps:
        migrations_path = os.path.join(os.getcwd(), app, 'migrations')
        if os.path.exists(migrations_path):
            print(f"Czyszczenie folderu: {migrations_path}")
            for file in os.listdir(migrations_path):
                file_path = os.path.join(migrations_path, file)
                if file != '__init__.py' and os.path.isfile(file_path):
                    os.remove(file_path)
                    print(f"Usunięto plik: {file_path}")
            print(f"Folder {migrations_path} został wyczyszczony.\n")
        else:
            print(f"Folder {migrations_path} nie istnieje.\n")

if __name__ == "__main__":
    apps = ['MSSQL', 'MySQL', 'Oracle']
    clean_migrations(apps)