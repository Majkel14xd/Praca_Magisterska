from django.contrib import admin
from django.urls import path
from sqlapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.index, name="index"),
    path("mysql/", views.indexmysql, name="mysql"),
    path("oracle/", views.indexoracle, name="oracle"),
    path("mssql/", views.indexmssql, name="mssql"),
    path("mssql/CRUD/", views.CRUDmssql, name="CRUDmssql"),
    path("mssql/SQLInjection/", views.SQLInjectionmssql, name="SQLInjectionmssql"),
    path("mssql/Transaction/", views.Transactionmssql, name="Transactionmssql"),
    path("mysql/CRUD/", views.CRUDmysql, name="CRUDmysql"),
    path("mysql/SQLInjection/", views.SQLInjectionmysql, name="SQLInjectionmysql"),
    path("mysql/Transaction/", views.Transactionmysql, name="Transactionmysql"),
    path("oracle/CRUD/", views.CRUDoracle, name="CRUDoracle"),
    path("oracle/SQLInjection/", views.SQLInjectionoracle, name="SQLInjectionoracle"),
    path("oracle/Transaction/", views.Transactionoracle, name="Transactionoracle"),
    path('mssql/CRUD/create_table_mssql/', views.create_table_mssql, name='create_table_mssql'),
    path('mssql/CRUD/delete_table_mssql/', views.delete_table_mssql, name='delete_table_mssql'),
    path('mssql/CRUD/add_data_mssql/', views.add_data_mssql, name='add_data_mssql'),
    path('mssql/CRUD/delete_data_mssql/', views.delete_data_mssql, name='delete_data_mssql'),
    path('mssql/CRUD/update_data_mssql/', views.update_data_mssql, name='update_data_mssql'),
    path('mssql/CRUD/select_data_mssql/', views.select_data_mssql, name='select_data_mssql'),
    path("mssql/SQLInjection/SQLInjectionmssql_test/", views.SQLInjectionmssql_test, name="SQLInjectionmssql_test"),
    path("mssql/Transaction/transaction_atomic_mssql", views.transaction_atomic_mssql, name="transaction_atomic_mssql"),
    path("mssql/Transaction/transaction_autocommit_mssql", views.transaction_autocommit_mssql, name="transaction_autocommit_mssql"),
    path("mssql/Transaction/transaction_commit_rollback_mssql", views.transaction_commit_rollback_mssql, name="transaction_commit_rollback_mssql"),
    path("mssql/Transaction/transaction_savepoint_mssql", views.transaction_savepoint_mssql, name="transaction_savepoint_mssql"),
    path('api/scalability_test_msssql/', views.database_scalability_test_mssql, name="database_scalability_test_msssql"),

]