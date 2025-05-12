from django.shortcuts import render
def index(request):
    return render(request, "index.html")

def indexmysql(request):
    return render(request, "MySQL/index-mysql.html")

def indexoracle(request):
    return render(request, "Oracle/index-oracle.html")

def indexmssql(request):
    return render(request, "MSSQL/index-mssql.html")

def CRUDmssql(request):
    return render(request, "MSSQL/CRUD-mssql.html")

def SQLInjectionmssql(request):
    return render(request, "MSSQL/SQL-Injection-mssql.html")

def Transactionmssql(request):
    return render(request, "MSSQL/Transaction-mssql.html")

def CRUDmysql(request):
    return render(request, "MySQL/CRUD-mysql.html")

def SQLInjectionmysql(request):
    return render(request, "MySQL/SQL-Injection-mysql.html")

def Transactionmysql(request):
    return render(request, "MySQL/Transaction-mysql.html")

def CRUDmssql(request):
    return render(request, "MSSQL/CRUD-mssql.html")

def SQLInjectionoracle(request):
    return render(request, "Oracle/SQL-Injection-oracle.html")

def Transactionoracle(request):
    return render(request, "Oracle/Transaction-oracle.html")

def CRUDoracle(request):
    return render(request, "Oracle/CRUD-oracle.html")

def Check_permissions_mssql(request):
   return render(request, 'MSSQL/Permissions_check-mssql.html')    

def Check_permissions_mysql(request):
   return render(request, 'MySQL/Permissions_check-mysql.html')    

def Check_permissions_oracle(request):
   return render(request, 'Oracle/Permissions_check-oracle.html')    

