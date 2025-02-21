

CREATE TABLE produkty (
    id INT IDENTITY (1, 1) PRIMARY KEY,
    nazwa NVARCHAR (255) NOT NULL,
    cena DECIMAL(10, 2) NOT NULL,
    opis NVARCHAR (255) NULL
);

CREATE TABLE stanowisko (
    id INT IDENTITY (1, 1) PRIMARY KEY,
    stanowisko NVARCHAR (100) NOT NULL,
    opis NVARCHAR (255) NULL
);

CREATE TABLE pracownicy (
    id INT IDENTITY (1, 1) PRIMARY KEY,
    imie NVARCHAR (100) NOT NULL,
    nazwisko NVARCHAR (100) NOT NULL,
    id_stanowiska INT NOT NULL,
    FOREIGN KEY (id_stanowiska) REFERENCES stanowisko (id)
);

CREATE TABLE sprzedaz (
    id INT IDENTITY (1, 1) PRIMARY KEY,
    id_pracownika INT,
    id_produktu INT,
    data_sprzedazy DATETIME NOT NULL,
    FOREIGN KEY (id_pracownika) REFERENCES pracownicy (id) ON DELETE SET NULL,
    FOREIGN KEY (id_produktu) REFERENCES produkty (id) ON DELETE CASCADE
);