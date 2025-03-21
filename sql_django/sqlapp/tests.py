from django.test import TestCase
from django.db import transaction
from MSSQL.models import Produkt as ProduktMSSQL
from MySQL.models import Produkt as ProduktMySQL
from Oracle.models import Produkt as ProduktOracle
class TransactionTestCaseMSSQL(TestCase):
    databases = {'mssql'}
    
    def setUp(self):
        ProduktMSSQL.objects.using('mssql').create(nazwa="Test Produkt", cena=50.00, opis="Opis testowy")

    def test_transaction_atomic_mssql(self):
        try:
            with transaction.atomic(using='mssql'):
                ProduktMSSQL.objects.using('mssql').create(nazwa="Atomic Produkt", cena=100.00, opis="Opis Atomic")
                ProduktMSSQL.objects.using('mssql').filter(nazwa="Atomic Produkt").update(cena=150.00)
            produkt = ProduktMSSQL.objects.using('mssql').get(nazwa="Atomic Produkt")
            self.assertEqual(produkt.cena, 150.00)
        except Exception as e:
            self.fail(f"Test transaction_atomic_mssql nie powiódł się: {str(e)}")

    def test_transaction_savepoint_mssql(self):
        try:
            with transaction.atomic(using='mssql'):
                savepoint = transaction.savepoint(using='mssql')
                ProduktMSSQL.objects.using('mssql').create(nazwa="Savepoint Produkt", cena=400.00, opis="Opis Savepoint")
                ProduktMSSQL.objects.using('mssql').filter(nazwa="Savepoint Produkt").update(cena=450.00)
                transaction.savepoint_commit(savepoint, using='mssql')
            produkt = ProduktMSSQL.objects.using('mssql').get(nazwa="Savepoint Produkt")
            self.assertEqual(produkt.cena, 450.00)
        except Exception as e:
            self.fail(f"Test transaction_savepoint_mssql nie powiódł się: {str(e)}")