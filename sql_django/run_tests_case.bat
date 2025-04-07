@echo off
echo start test Transaction MSSQL
py manage.py test Oracle.tests.TransactionMSSQL
echo start test Transaction MySQL
py manage.py test Oracle.tests.TransactionMySQL
echo start test Transaction oracle
py manage.py test Oracle.tests.TransactionOracle  