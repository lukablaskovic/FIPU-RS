# Raspodijeljeni sustavi (2026/2027)

## VJEŽBA 3 – Konkurentna obrada zahtjeva prema poslužitelju "Kamere" (izvanredni studenti)

Šest simuliranih kamera broji prolaz vozila u Puli, Rovinju i Poreču. Vaš je zadatak izraditi klijent u Pythonu koji pomoću biblioteke `aiohttp` dohvaća očitanja i mjeri kako broj istodobnih zahtjeva utječe na trajanje dohvata.

Poslužitelj je dostupan putem interneta. Klijent pokrećete na svojem računalu.

**Datum vježbe**: 26.11.2026.  
**Adresa poslužitelja** — `https://fipubot.unipu.hr/rs3`  
**Swagger dokumentacija** — <https://fipubot.unipu.hr/rs3/docs>

Zadatak je moguće raditi **samostalno ili u paru**.

### Predznanje

- **RS1 i RS2** — funkcije, liste, rječnici i grupiranje podataka.
- **RS3** — korutine, `async`/`await`, `asyncio.gather()` i mjerenje vremena izvođenja.
- **RS4** — `aiohttp.ClientSession`, HTTP statusi, timeout, ograničavanje konkurentnosti, retry i backoff

### Zadatak 0 – Pristup poslužitelju

#### → 0,5 bodova

1. Provjerite dostupnost poslužitelja sa svojeg računala:

   ```bash
   curl https://fipubot.unipu.hr/rs3/health
   ```

   Očekujete status `200` i JSON odgovor s poljem `status`. U klijentu postavite `BASE_URL = "https://fipubot.unipu.hr/rs3"` i gradite URL svake rute kao u primjeru `f"{BASE_URL}/health"`.

2. Otvorite [Swagger dokumentaciju](https://fipubot.unipu.hr/rs3/docs). Za svaku rutu zapišite HTTP metodu i putanju.

3. Ako već imate račun za ovu vježbu, prijavite se postojećom lozinkom. Pri prvoj registraciji pošaljite svoju adresu `@unipu.hr` na `POST /auth/register` i spremite lozinku iz odgovora. Ponovna registracija iste adrese vraća `409`.

4. U klijentu pozovite `POST /auth/login` s poljima `unipu_email` i `lozinka`. Pročitajte `access_token` i pri svakom zahtjevu za kamere dodajte zaglavlje `Authorization: Bearer <access_token>`. Za provjeru u Swaggeru kliknite **Authorize** i unesite token.

5. Napišite dvije `curl` naredbe: prvom zatražite token, a drugom pomoću tokena dohvatite popis kamera. U primjeru za predaju upotrijebite varijable za lozinku i token.

6. Pozovite `GET /kamere` iz klijenta i ispišite oznaku, grad i ulaz svake kamere. Oznake upotrijebite u sljedećem zadatku.

### Zadatak 1 – Sekvencijalni i konkurentni dohvat podataka

#### → 0,5 bodova

1. Za svaku kameru s popisa dohvatite `GET /kamere/{kamera_id}/ocitanje`. Odaberite interval `jutro` ili `noć` i koristite ga u svim mjerenjima. Pogledajte kako definirati zahtjeve te koje su moguće vrijednosti ulaznih podataka na temelju Swagger dokumentacije.

U zajedničkoj HTTP sesiji najprije dohvatite očitanja jedno po jedno. Zatim ponovite dohvat konkurentno pomoću `asyncio.gather()`. 

Uz `asyncio.Semaphore` isprobajte dva ograničenja iz tablice. 

Mjerite vrijeme od slanja prvog zahtjeva za očitanje do primitka posljednjeg odgovora.

| Način dohvata | Izmjereno trajanje (s) | Broj uspješnih očitanja |
|---|---:|---:|
| Sekvencijalno | | |
| Konkurentno, **najviše 2 aktivna zahtjeva** | | |
| Konkurentno, **najviše 6 aktivnih zahtjeva** | | |

Vrijednosti vozila se nasumično generiraju pri svakom očitanju pa se zbrojevi između mjerenja mogu razlikovati. U jednoj rečenici objasnite razliku u izmjerenom trajanju.

_____________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________

### Zadatak 2 – Testiranje konkurentnosti

#### → 1,5 bodova

1. **Testirajte scenarije na kameri `PU-02`.** Pošaljite zahtjev na `GET /kamere/PU-02/ocitanje` sa `scenarij=normalno`, a zatim sa `scenarij=poteskoce`. U drugom scenariju ručno pošaljite dva zahtjeva, prvi s `pokusaj=1`, a drugi s `pokusaj=2`. Zapišite HTTP status svakog odgovora.

2. **Implementirajte ponovni pokušaj (*retry*).** Napišite korutinu za dohvat očitanja proizvoljne kamere. Ako dobijete `503` ili istekne vrijeme čekanja, ponovite zahtjev i povećajte parametar `pokusaj`. Dopustite najviše tri pokušaja po očitanju. Nakon uspješnog odgovora odmah vratite rezultat. Provjerite da za `PU-02` u scenariju `poteskoce` klijent sam dođe do očitanja.

3. **Dodajte eksponencijalni *backoff*.** Prije drugog pokušaja pričekajte 0,5 s, a prije trećeg 1 s koristeći korutinu za čekanje. Za provjeru upotrijebite kameru `RO-02` sa `scenarij=poteskoce` i timeoutom od 1 s po zahtjevu. Ispišite broj svakog pokušaja i trajanje čekanja između pokušaja.

4. **Pošaljite više od 150 konkurentnih zahtjeva.** S vlastite studentske adrese pokrenite jedan skup od 160 zahtjeva za očitanje u scenariju `normalno`. Za ovaj pokus uklonite semafor iz Zadatka 1 i u zajedničkoj sesiji postavite `aiohttp.TCPConnector(limit=160)` kako bi svih 160 zahtjeva moglo biti aktivno. 

   Zabilježite koliko je prvih pokušaja vratilo `200`, koliko `429` i **koju vrijednost zaglavlja** `Retry-After` vraća poslužitelj. Zapišite rezultat. Ako svi zahtjevi uspiju, zabilježite i taj ishod. Na javnom poslužitelju broj zahtjeva koji se vremenski preklapaju ovisi i o mreži.

   ____________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________________

5. **Automatizirajte čekanje nakon odgovora `429`.** Pročitajte broj sekundi iz zaglavlja `Retry-After`, pričekajte toliko pomoću korutine za čekanje i ponovite samo taj zahtjev ako je preostao još koji pokušaj. Ponovite pokus iz prethodne točke i zabilježite koliko je odbijenih zahtjeva naknadno uspjelo.

#### Tablica scenarija (hardkodirano na poslužitelju):

| Vrijednost            | Kamera               | Ponašanje                                                    |
| --------------------- | -------------------- | ------------------------------------------------------------ |
| `normalno` *(zadano)* | Sve kamere           | Nakon približno **0,3 s** vraća `200` i očitanje.            |
| `poteskoce`           | `PU-02`              | Za `pokusaj=1` odmah vraća `503`. Za `pokusaj=2` ili veći vraća `200` nakon približno **0,3 s**. Ako se `pokusaj` izostavi, koristi se `1`. |
| `poteskoce`           | `RO-02`              | Pri svakom pokušaju čeka **3 s** pa vraća `200`. Klijentu s timeoutom od **1 s** zahtjev će isteći. |
| `poteskoce`           | Ostale četiri kamere | Nakon približno **0,3 s** vraća `200` i očitanje.            |

#### Dnevna i noćna očitanja (interval) (hardkodirano na poslužitelju):

| Razdoblje   | Vrijednost parametra | Broj prolazaka po očitanju            |
| ----------- | -------------------- | ------------------------------------- |
| Dan (jutro) | `jutro` *(zadano)*   | Nasumičan cijeli broj od **0 do 100** |
| Noć         | `noć`                | Nasumičan cijeli broj od **0 do 20**  |

### Zadatak 3 – Istodobna očitanja različitih studenata

#### → 0,5 bodova

U grupnom chatu ili na videopozivu dogovorite zajednički početak pokusa. Pripremite klijente unaprijed i pokrenite ih na isti znak. Svaki student neka sa svojim JWT-om pošalje po jedan zahtjev za kameru `RO-02` sa `scenarij=poteskoce` i timeoutom od 5 s. 

Očitanje traje približno 3 s pa se zahtjevi mogu preklopiti. Povećavajte broj sudionika dok netko ne dobije `429` i usporedite statuse prvih pokušaja. U chatu podijelite broj sudionika, HTTP statuse i vrijednost zaglavlja `Retry-After` iz odbijenog zahtjeva.

**Koliko različitih studenata može istovremeno obrađivati poslužitelj?** __________

### Predaja vježbe

U direktorij `vjezbe_3` svojeg repozitorija za vježbe spremite Python klijent i `README.md` s naredbom za pokretanje, popunjenom tablicom mjerenja i primjerom završnog izvještaja. Lozinku i JWT izostavite iz repozitorija i primjera ispisa.

Na Merlin predajte poveznicu na direktorij s rješenjem.
