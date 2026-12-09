CREATE TABLE IF NOT EXISTS proizvodi (
    id INTEGER PRIMARY KEY,
    naziv TEXT NOT NULL,
    cijena_eur INTEGER NOT NULL
);

INSERT OR IGNORE INTO proizvodi (id, naziv, cijena_eur) VALUES (7, 'Tipkovnica', 40);

SELECT naziv, cijena_eur FROM proizvodi WHERE id = 7;
