from django.test import TransactionTestCase
from .models import Produkt
from django.db import transaction,IntegrityError

class TransactionOracle(TransactionTestCase):
    databases = {'default', 'oracle'}
    def setUp(self):
        Produkt.objects.create(nazwa='Produkt1', cena=100.00, opis="Produkt1")
        Produkt.objects.create(nazwa='Produkt2', cena=200.00, opis="Produkt2")

    def test_atomic_transaction_success(self):
        """Test powodzenia transakcji atomic."""
        self.assertEqual(Produkt.objects.count(), 2)

        with transaction.atomic():
            Produkt.objects.create(nazwa="Produkt3", cena=100.00, opis="Opis Atomic")
            Produkt.objects.filter(nazwa="Produkt3").update(cena=150.00)

        self.assertEqual(Produkt.objects.count(), 3)
        produkt = Produkt.objects.get(nazwa="Produkt3")
        self.assertEqual(produkt.cena, 150.00)

    def test_atomic_transaction_rollback(self):
        """Test rollback w przypadku błędu w transakcji atomic."""
        self.assertEqual(Produkt.objects.count(), 2)

        try:
            with transaction.atomic(using='oracle_test'):  
                Produkt.objects.create(nazwa="Produkt3", cena=100.00, opis="Opis Atomic")
                raise ValueError("Wymuszony błąd w transakcji")
        except ValueError:
            pass
        self.assertEqual(Produkt.objects.count(), 2)

    def test_transaction_commit_success(self):
        """Test powodzenia transakcji z ręcznym commit."""
        transaction.set_autocommit(False, using='oracle_test')

        try:
            Produkt.objects.create(nazwa="Produkt3", cena=300.00, opis="Opis")
            Produkt.objects.filter(nazwa="Produkt3").update(cena=350.00)
            transaction.commit(using='oracle_test')
        except Exception:
            transaction.rollback(using='oracle_test')
            self.fail("Transakcja nie powinna się nie powieść")

        produkt = Produkt.objects.get(nazwa="Produkt3")
        self.assertEqual(produkt.cena, 350.00)
        self.assertEqual(Produkt.objects.count(), 3)

        transaction.set_autocommit(True, using='oracle_test')

    def test_transaction_commit_rollback(self):
        """Test rollback w przypadku błędu w transakcji z ręcznym commit."""
        transaction.set_autocommit(False, using='oracle_test')

        try:
            Produkt.objects.create(nazwa="Produkt3", cena=300.00, opis="Opis")
            raise IntegrityError("Wymuszony błąd w transakcji")
        except IntegrityError:
            transaction.rollback(using='oracle_test')

        self.assertEqual(Produkt.objects.count(), 2)  

        transaction.set_autocommit(True, using='oracle_test')

    def test_transaction_autocommit_success(self):
        """Test powodzenia transakcji z autocommit."""
        with transaction.atomic(using='oracle_test'):
            Produkt.objects.create(nazwa="Produkt4", cena=400.00, opis="Opis Autocommit")
            Produkt.objects.filter(nazwa="Produkt4").update(cena=450.00)

        produkt = Produkt.objects.get(nazwa="Produkt4")
        self.assertEqual(produkt.cena, 450.00)
        self.assertEqual(Produkt.objects.count(), 3)

    def test_transaction_autocommit_rollback(self):
        """Test rollback w przypadku błędu w transakcji z autocommit."""
        try:
            with transaction.atomic(using='oracle_test'):
                Produkt.objects.create(nazwa="Produkt5", cena=500.00, opis="Opis Autocommit")
                raise ValueError("Wymuszony błąd w transakcji")
        except ValueError:
            pass

        self.assertFalse(Produkt.objects.filter(nazwa="Produkt5").exists())  
        self.assertEqual(Produkt.objects.count(), 2)