@echo off
echo start makemigrations
python ./makemigrations.py
echo start migrations
python ./migrations.py
pause