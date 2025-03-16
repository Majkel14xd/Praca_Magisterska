SELECT TOP(10)
    sprzedaz.id AS ID,
    pracownicy.imie AS Imie,
    pracownicy.nazwisko AS Nazwisko,
    stanowisko.stanowisko AS Stanowisko,
    sprzedaz.data_sprzedazy AS Data_sprzedazy,
    produkty.nazwa AS Produkt
FROM
    sprzedaz
    LEFT JOIN pracownicy ON sprzedaz.id_pracownika = pracownicy.id
    LEFT JOIN stanowisko ON pracownicy.id_stanowiska = stanowisko.id
    LEFT JOIN produkty ON sprzedaz.id_produktu = produkty.id;