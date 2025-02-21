
CREATE TABLE produkty (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nazwa VARCHAR(255) NOT NULL,
    cena DECIMAL(10, 2) NOT NULL,
    opis VARCHAR(255) NULL
);

CREATE TABLE stanowisko (
    id INT AUTO_INCREMENT PRIMARY KEY,
    stanowisko VARCHAR(100) NOT NULL,
    opis VARCHAR(255) NULL
);


CREATE TABLE pracownicy (
    id INT AUTO_INCREMENT PRIMARY KEY,
    imie VARCHAR(100) NOT NULL,
    nazwisko VARCHAR(100) NOT NULL,
    id_stanowiska INT NOT NULL,
    FOREIGN KEY (id_stanowiska) REFERENCES stanowisko (id)
);


CREATE TABLE sprzedaz (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_pracownika INT,
    id_produktu INT,
    data_sprzedazy DATETIME NOT NULL,
    FOREIGN KEY (id_pracownika) REFERENCES pracownicy (id) ON DELETE SET NULL,
    FOREIGN KEY (id_produktu) REFERENCES produkty (id) ON DELETE CASCADE
);