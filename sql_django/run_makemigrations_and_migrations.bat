@echo off
echo start makemigrations
python ./makemigrations-MSSQL.py
python ./makemigrations-MySQL.py
python ./makemigrations-Oracle.py
echo start migrations
python ./migrations-MSSQL.py
python ./migrations-MySQL.py
python ./migrations-Oracle.py
pause