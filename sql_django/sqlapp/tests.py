from django.test import TestCase
from django.db import transaction
from MSSQL.models import Produkt as ProduktMSSQL

class TransactionTestCaseMSSQL(TestCase):
    # Ustawienie bazy danych MSSQL jako jedynej używanej w testach
    databases = {'mssql'}

    # Wyłączenie automatycznych transakcji w testach
    _disable_atomic_test_case = True

    def setUp(self):
        # Przygotowanie danych testowych w bazie MSSQL
        ProduktMSSQL.objects.using('mssql').create(nazwa="Test Produkt", cena=50.00, opis="Opis testowy")

    def test_transaction_atomic_mssql(self):
        """Test transakcji z użyciem `transaction.atomic`."""
        try:
            with transaction.atomic(using='mssql'):
                ProduktMSSQL.objects.using('mssql').create(nazwa="Atomic Produkt", cena=100.00, opis="Opis Atomic")
                ProduktMSSQL.objects.using('mssql').filter(nazwa="Atomic Produkt").update(cena=150.00)
            produkt = ProduktMSSQL.objects.using('mssql').get(nazwa="Atomic Produkt")
            self.assertEqual(produkt.cena, 150.00)
        except Exception as e:
            self.fail(f"Test transaction_atomic_mssql nie powiódł się: {str(e)}")

    def test_transaction_autocommit_mssql(self):
        """Test transakcji z użyciem `transaction.set_autocommit`."""
        try:
            transaction.set_autocommit(False, using='mssql')
            ProduktMSSQL.objects.using('mssql').create(nazwa="Autocommit Produkt", cena=200.00, opis="Opis Autocommit")
            ProduktMSSQL.objects.using('mssql').filter(nazwa="Autocommit Produkt").update(cena=250.00)
            transaction.commit(using='mssql')
            produkt = ProduktMSSQL.objects.using('mssql').get(nazwa="Autocommit Produkt")
            self.assertEqual(produkt.cena, 250.00)
        except Exception as e:
            transaction.rollback(using='mssql')
            self.fail(f"Test transaction_autocommit_mssql nie powiódł się: {str(e)}")
        finally:
            transaction.set_autocommit(True, using='mssql')

    def test_transaction_commit_rollback_mssql(self):
        """Test transakcji z użyciem `transaction.commit` i `transaction.rollback`."""
        try:
            transaction.set_autocommit(False, using='mssql')
            ProduktMSSQL.objects.using('mssql').create(nazwa="Commit Produkt", cena=300.00, opis="Opis Commit")
            ProduktMSSQL.objects.using('mssql').filter(nazwa="Commit Produkt").update(cena=350.00)
            transaction.commit(using='mssql')
            produkt = ProduktMSSQL.objects.using('mssql').get(nazwa="Commit Produkt")
            self.assertEqual(produkt.cena, 350.00)
        except Exception as e:
            transaction.rollback(using='mssql')
            self.fail(f"Test transaction_commit_rollback_mssql nie powiódł się: {str(e)}")
        finally:
            transaction.set_autocommit(True, using='mssql')

    def test_transaction_savepoint_mssql(self):
        """Test transakcji z użyciem `transaction.savepoint`."""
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