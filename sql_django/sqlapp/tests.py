from django.test import TestCase
from django.db import connections, OperationalError
class DatabasePermissionTests(TestCase):
    databases = {
        'default',

        'oracle_userfull',
 
    }

    def try_query(self, alias, query, should_fail=False):
        try:
            with connections[alias].cursor() as cursor:
                cursor.execute(query)
            if should_fail:
                self.fail(f"Query '{query}' on {alias} should have failed but succeeded.")
        except OperationalError as e:
            if not should_fail:
                self.fail(f"Query '{query}' on {alias} failed unexpectedly: {e}")


    # ORACLE tests
    def test_oracle_fulluser_permissions(self):
        self.try_query('oracle_userfull', 'SELECT * FROM sprzedaz')
        self.try_query('oracle_userfull', 'DELETE FROM sprzedaz')

