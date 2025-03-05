SELECT s.id, p.imie, p.nazwisko, st.stanowisko, s.data_sprzedazy, pr.nazwa
FROM
    sprzedaz s
    JOIN pracownicy p ON s.id_pracownika = p.id
    JOIN stanowisko st ON p.id_stanowiska = st.id
    JOIN produkty pr ON s.id_produktu = pr.id
ORDER BY s.data_sprzedazy DESC
OFFSET
    0 ROWS FETCH NEXT 10 ROWS ONLY;