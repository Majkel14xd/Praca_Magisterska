--MSSQL
DECLARE @sql NVARCHAR(MAX) = N'';

-- Usunięcie wszystkich kluczy obcych
SELECT
    @sql = @sql + 'ALTER TABLE [' + OBJECT_NAME (parent_object_id) + '] DROP CONSTRAINT [' + name + '];' + CHAR(13)
FROM sys.foreign_keys;

EXEC sp_executesql @sql;

-- Resetowanie zmiennej do przechowywania poleceń DROP TABLE
SET @sql = N'';

-- Pobranie wszystkich tabel i generowanie poleceń DROP TABLE
SELECT @sql = @sql + 'DROP TABLE [' + TABLE_NAME + '];' + CHAR(13)
FROM INFORMATION_SCHEMA.TABLES
WHERE
    TABLE_TYPE = 'BASE TABLE';

EXEC sp_executesql @sql;
--Oracle
BEGIN
    -- Usunięcie wszystkich kluczy obcych
    FOR rec IN (SELECT table_name, constraint_name FROM user_constraints WHERE constraint_type = 'R') LOOP
        EXECUTE IMMEDIATE 'ALTER TABLE ' || rec.table_name || ' DROP CONSTRAINT ' || rec.constraint_name;
    END LOOP;

    -- Usunięcie wszystkich tabel
    FOR rec IN (SELECT table_name FROM user_tables) LOOP
        EXECUTE IMMEDIATE 'DROP TABLE ' || rec.table_name || ' CASCADE CONSTRAINTS';
    END LOOP;
END;
/

--MySQL
USE djangosql

SET foreign_key_checks = 0;

TRUNCATE tablename;
/
/
do this for each table you want emptied
SET foreign_key_checks = 1;

SELECT CONCAT(
        'DROP TABLE ', GROUP_CONCAT(table_name), ';'
    ) AS statement
FROM information_schema.tables
WHERE
    table_schema = 'djangosql'

DROP TABLE auth_group,
auth_group_permissions,
auth_permission,
auth_user,
auth_user_groups,
auth_user_user_permissions,
django_admin_log,
django_content_type,
django_migrations,
django_session,
pracownicy,
produkty,
sprzedaz,
stanowisko;