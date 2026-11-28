# Vježba 3 – poslužitelj simuliranih prometnih kamera

## Lokalno pokretanje na laptopu

Iz ovog direktorija pokrenite sljedeće naredbe u Pythonu 3.12 ili novijem.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make dev
```

Poslužitelj automatski generira ključ za potpisivanje tokena i čuva ga u `.local/jwt.key` za sljedeća pokretanja.

## Prijava i slanje zahtjeva

Na <http://127.0.0.1:8000/docs> dostupne su dvije javne rute.

| Zahtjev | JSON tijelo | Rezultat |
|---|---|---|
| `POST /auth/register` | `{"unipu_email":"ana.horvat@unipu.hr"}` | Vraća polje `lozinka` sa šest znakova. Za već registriranu adresu vraća HTTP 409. |
| `POST /auth/login` | `{"unipu_email":"ana.horvat@unipu.hr","lozinka":"ABC234"}` | Zamijenite primjer lozinkom iz registracije. Uspješna prijava vraća JWT koji vrijedi jedan sat. |

Adresa je samoprijavljena. Lozinku spremite pri prvoj registraciji. Tablica `studenti` u `.local/studenti.sqlite3` sadrži adresu i sažetak lozinke. Sačuvajte i `.local/jwt.key` jer se koristi pri generiranju lozinki i potpisivanju tokena.

Kopirajte vrijednost `access_token` u **Authorize**. Python klijent isti token šalje u zaglavlju svakog zahtjeva kao `Authorization: Bearer <access_token>`. Middleware iz tokena čita adresu i zapisuje je u terminal zajedno s HTTP metodom, putanjom i statusom odgovora.

| Zahtjev | Rezultat |
|---|---|
| `GET /health` | Provjera dostupnosti bez tokena. Vraća HTTP 200 i `{"status":"ok"}`. |
| `GET /kamere` | Popis šest kamera u Puli, Rovinju i Poreču. |
| `GET /kamere/PU-01/ocitanje?interval=jutro` | Broj vozila, grad i ulaz za zadanu kameru. Zadani interval `jutro` daje 0–100 prolazaka, a `noć` daje 0–20. U normalnom scenariju kamera čeka 0,3 s. |
| `GET /kamere/PU-02/ocitanje?scenarij=poteskoce&pokusaj=1` | HTTP 503. Pri sljedećem pokušaju klijent šalje `pokusaj=2` i dobiva očitanje. |
| `GET /kamere/RO-02/ocitanje?scenarij=poteskoce` | Odgovor stiže nakon 3 s. Za vježbu klijent može postaviti timeout na 1 s. |

Poslužitelj prihvaća do 120 istodobnih očitanja po radnom procesu, zajednički za sve kamere i studente. Istodobno ih može dohvaćati najviše pet različitih studenata po procesu. Sva aktivna očitanja iste adrese zauzimaju jedno studentsko mjesto, koje se oslobađa po završetku posljednjeg očitanja. Zahtjev šestog studenta ili zahtjev preko ograničenja od 120 očitanja odmah dobiva HTTP 429 i zaglavlje `Retry-After: 30`. Klijent tada treba pričekati 30 sekundi prije ponovnog pokušaja.

`make dev` pokreće Uvicorn na svim IPv4 sučeljima na portu 8000. S drugog računala na istoj mreži provjerite dostupnost naredbom `curl http://<IP-laptopa>:8000/health`. Za prijavu sa studentskih uređaja poslužite API preko HTTPS-a, primjerice HTTPS tunelom do lokalnog porta. Laptop mora ostati budan dok studenti rade.
