--MYSQL
CREATE USER 'fulluser' @'%' IDENTIFIED BY 'fullpass';

GRANT ALL PRIVILEGES ON djangosql TO 'fulluser' @'%';

CREATE USER 'basicuser' @'%' IDENTIFIED BY 'basicpass';

GRANT SELECT ON djangosql TO 'basicuser' @'%';

CREATE USER 'nouser' @'%' IDENTIFIED BY 'nopass';
-- MSSQL
CREATE LOGIN fulluser WITH PASSWORD = 'fullpass';

USE djangosql;

CREATE USER fulluser FOR LOGIN fulluser;

ALTER ROLE db_owner ADD MEMBER fulluser;

CREATE LOGIN basicuser WITH PASSWORD = 'basicpass';

USE djangosql;

CREATE USER basicuser FOR LOGIN basicuser;

GRANT SELECT TO basicuser;

CREATE LOGIN nouser WITH PASSWORD = 'nopass';

USE djangosql;

CREATE USER nouser FOR LOGIN nouser;
-- Oracle
CREATE USER c##fulluser IDENTIFIED BY fullpass;
CREATE USER c##basicuser IDENTIFIED BY basicpass;
CREATE USER c##nouser IDENTIFIED BY nopass;
GRANT CREATE SESSION TO c##fulluser;
GRANT CREATE SESSION TO c##basicuser;
GRANT CREATE SESSION TO c##nouser;
GRANT DBA TO c##fulluser;
GRANT CONNECT, RESOURCE TO c##fulluser;
GRANT UNLIMITED TABLESPACE TO c##fulluser;
GRANT CONNECT, RESOURCE TO c##basicuser;
GRANT UNLIMITED TABLESPACE TO c##basicuser;
GRANT SELECT ON djangosql.produkty TO c##basicuser;