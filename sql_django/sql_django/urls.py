from django.contrib import admin
from django.urls import path
from sqlapp import views as sqlapp_views
from MSSQL import views as mssql_views
from MySQL import views as mysql_views
from Oracle import views as oracle_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", sqlapp_views.index, name="index"),
    path("mysql/", sqlapp_views.indexmysql, name="mysql"),
    path("oracle/", sqlapp_views.indexoracle, name="oracle"),
    path("mssql/", sqlapp_views.indexmssql, name="mssql"),
    path("mssql/CRUD/", sqlapp_views.CRUDmssql, name="CRUDmssql"),
    path("mssql/SQLInjection/", sqlapp_views.SQLInjectionmssql, name="SQLInjectionmssql"),
    path("mssql/Transaction/", sqlapp_views.Transactionmssql, name="Transactionmssql"),
    path("mysql/CRUD/", sqlapp_views.CRUDmysql, name="CRUDmysql"),
    path("mysql/SQLInjection/", sqlapp_views.SQLInjectionmysql, name="SQLInjectionmysql"),
    path("mysql/Transaction/", sqlapp_views.Transactionmysql, name="Transactionmysql"),
    path("oracle/CRUD/", sqlapp_views.CRUDoracle, name="CRUDoracle"),
    path("oracle/SQLInjection/", sqlapp_views.SQLInjectionoracle, name="SQLInjectionoracle"),
    path("oracle/Transaction/", sqlapp_views.Transactionoracle, name="Transactionoracle"),
    path('mssql/CRUD/create_table_mssql/', mssql_views.create_table_mssql, name='create_table_mssql'),
    path('mssql/CRUD/delete_table_mssql/', mssql_views.delete_table_mssql, name='delete_table_mssql'),
    path('mssql/CRUD/add_data_mssql/', mssql_views.add_data_mssql, name='add_data_mssql'),
    path('mssql/CRUD/delete_data_mssql/', mssql_views.delete_data_mssql, name='delete_data_mssql'),
    path('mssql/CRUD/update_data_mssql/', mssql_views.update_data_mssql, name='update_data_mssql'),
    path('mssql/CRUD/select_data_mssql/', mssql_views.select_data_mssql, name='select_data_mssql'),
    path("mssql/SQLInjection/SQLInjectionmssql_test/", mssql_views.SQLInjectionmssql_test, name="SQLInjectionmssql_test"),
    path("mssql/Transaction/transaction_atomic_mssql", mssql_views.transaction_atomic_mssql, name="transaction_atomic_mssql"),
    path("mssql/Transaction/transaction_autocommit_mssql", mssql_views.transaction_autocommit_mssql, name="transaction_autocommit_mssql"),
    path("mssql/Transaction/transaction_commit_rollback_mssql", mssql_views.transaction_commit_rollback_mssql, name="transaction_commit_rollback_mssql"),
    path('api/database_scalability_test_mssql/', mssql_views.database_scalability_test_mssql, name="database_scalability_test_mssql"),
    path('mysql/CRUD/create_table_mysql/', mysql_views.create_table_mysql, name='create_table_mysql'),
    path('mysql/CRUD/delete_table_mysql/', mysql_views.delete_table_mysql, name='delete_table_mysql'),
    path('mysql/CRUD/add_data_mysql/', mysql_views.add_data_mysql, name='add_data_mysql'),
    path('mysql/CRUD/delete_data_mysql/', mysql_views.delete_data_mysql, name='delete_data_mysql'),
    path('mysql/CRUD/update_data_mysql/', mysql_views.update_data_mysql, name='update_data_mysql'),
    path('mysql/CRUD/select_data_mysql/', mysql_views.select_data_mysql, name='select_data_mysql'),
    path("mysql/SQLInjection/SQLInjectionmysql_test/", mysql_views.SQLInjectionmysql_test, name="SQLInjectionmysql_test"),
    path("mysql/Transaction/transaction_atomic_mysql", mysql_views.transaction_atomic_mysql, name="transaction_atomic_mysql"),
    path("mysql/Transaction/transaction_autocommit_mysql", mysql_views.transaction_autocommit_mysql, name="transaction_autocommit_mysql"),
    path("mysql/Transaction/transaction_commit_rollback_mysql", mysql_views.transaction_commit_rollback_mysql, name="transaction_commit_rollback_mysql"),
    path('api/database_scalability_test_mysql/', mysql_views.database_scalability_test_mysql, name="database_scalability_test_mysql"),
]