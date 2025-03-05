"""
URL configuration for sql_django project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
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
]
