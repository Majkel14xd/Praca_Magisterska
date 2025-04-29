@echo off
echo clear migrations files
python clear_migrations_files.py
echo start makemigrations
python ./makemigrations.py
echo start migrations
python ./migrations.py
pause