UPDATE TOP (100) sprzedaz
SET
    data_sprzedazy = '2024-12-31 23:59:59'
WHERE
    YEAR(data_sprzedazy) = 2024;