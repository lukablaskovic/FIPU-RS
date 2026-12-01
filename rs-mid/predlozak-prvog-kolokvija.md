# Raspodijeljeni sustavi - primjer prvog kolokvija

**Akademska godina** 2026./2027.  
**Datum**: 30.11.2026.

**Vrijeme za rješavanje**: 120 min

**Ime i prezime** _____________________________________________________________________________  **JMBAG** ______________________________________________________________________________

## A. Teorija (13 bodova)

**1. (2 boda)** Objasnite razliku između konkurentnog (*engl. concurrency*) i paralelnog (*engl. parallelism*) izvršavanja Python koda.

- Opišite način izvršavanja radnih zadataka u oba pristupa, njihovu ovisnost o broju procesorskih jezgri te ukratko navedite neke Python biblioteke omogućuju pojedini pristup.

**2. (3 boda)** Objasnite mehanizme *Event loop* i GIL (*engl. Global Interpreter Lock*) u Pythonu. Opišite njihovu ulogu i način rada te objasnite kako utječu na konkurentno izvršavanje Python koda u jednodretvenom načinu rada.

- Koje ograničenje postavlja GIL u standardnoj CPython implementaciji?

- Objasnite dvije osnovne radnje/operacije koje obavlja Event loop.

**3. (3 boda)** Navedite osnovne gradivne elemente HTTP zahtjeva i HTTP odgovora. Koje su razlike i sličnosti?

- Naglasite obavezne i opcionalne dijelove zahtjeva, odnosno odgovora.

- Navedite osnovne HTTP metode i što koja znači

- Među navedenim metodama, koje su idempotentne, a koje nisu?

**4. (2 boda)** Navedite i objasnite barem tri primjera blokirajućeg (engl. blocking) koda

- Objasnite što se događa kada se blokirajuća operacija izvršava unutar asinkrone korutine

- Razmislite - može li `asyncio` u jednoj dretvi ubrzati dva CPU-intenzivna izračuna napisana u čistom Pythonu?

**5. (3 boda)** Objasni sljedeće pojmove:

- Ograničavanje konkurentnosti na klijentskoj strani

- Retry i backoff mehanizmi na klijentskoj strani

- Awaitable Python objekti (*awaitables*)

<div style="page-break-after: always;"></div>

## B. Kodiranje (27 bodova)

### Zadatak 1 (10 bodova)

**1.1 (3 boda)** Definirajte sinkronu funkciju `send_SMS(message: str, phone_number: str) -> None` koja simulira slanje SMS poruke `message` na `phone_number`. Funkcija ispisuje poruku o zaprimanju SMS poruke i broj na koji se šalje, a nakon toga simulira slanje fiksnim čekanjem od 2 sekunde. Nakon isteka vremena, funkcija ispisuje poruku o uspješnom slanju SMS poruke.

- U funkciji `main_sync()` pošaljite tri različite poruke na tri različita broja, jednu za drugom. Izmjerite i ispišite vrijeme od početka prvog do završetka posljednjeg slanja.

**1.2 (4 boda)** Definirajte korutinu `async_send_SMS(message: str, phone_number: str) -> None` s istim ispisima kao u 1.1. Svako slanje simulirajte asinkronim čekanjem od 2 sekunde.

- U korutini `main_async()` dvaput pošaljite iste tri poruke na iste brojeve kao u 1.1. Prvi put pokrenite sva tri slanja konkurentno pomoću `asyncio.gather()`. Kad sva tri završe, ponovno ih pokrenite kao tri zasebna zadatka i pričekajte da svi završe bez poziva `gather()`.
- Za svaki način slanja zasebno izmjerite i ispišite ukupno vrijeme potrebno da se pošalju sve tri poruke. Oba vremena usporedite sa sekvencijalnim slanjem iz 1.1 i objasnite kada *event loop* može nastaviti rad druge korutine.

```python
import asyncio
import time

def main_sync():
    ...  # 1.1: izmjerite tri sekvencijalna slanja.

async def main_async():
    ...  # 1.2: zasebno izmjerite slanje s gather() i bez njega.
    ...  # 1.3: ponovno pošaljite sve tri poruke uz zajednički semafor.

if __name__ == "__main__":
    main_sync()
    asyncio.run(main_async())
```

**1.3 (3 boda)** Pokrenite sva tri slanja SMS poruka iz točke 1.2 konkurentno. Jednim zajedničkim semaforom iz biblioteke `asyncio` ograničite slanje na najviše dvije poruke istodobno. Oslobodite mjesto tek kad slanje poruke završi. Izmjerite i ispišite ukupno trajanje, usporedite ga s vremenom slanja pomoću `gather()` iz 1.2 i objasnite razliku.

### Zadatak 2 (17 bodova)

Na Marsu trenutno djeluju dva NASA-ina istraživačka *rovera*: "Curiosity" i "Perseverance". Ovi roboti su autonomna vozila opremljena naprednim senzorima i instrumentima koji im omogućuju prikupljanje podataka o marsovskoj okolini, geološkim značajkama te mogućim tragovima života. Komunikacija između *rovera* i Zemlje fascinantan je spoj sofisticiranog inženjeringa, astrofizike te računalnih i komunikacijskih tehnologija.

Udaljenost između Zemlje i Marsa mijenja se od približno 54,6 do 400 milijuna kilometara, ovisno o njihovu položaju u orbitama. Zato radiosignal u jednom smjeru putuje otprilike od 3 do 22,4 min.

Iako je moguća izravna veza sa Zemljom, *roveri* znanstvene podatke uglavnom šalju preko letjelica koje kruže oko Marsa, tzv. *Mars orbitera*. Veza od *rovera* do orbitera omogućuje prijenos do 2 Mbit/s. Orbiter zatim svojim snažnijim komunikacijskim sustavom prenosi podatke na Zemlju - naravno, to ne čine preko HTTP ili TCP/IP protokola :)

Simulirajte **jednosmjerni prijenos podataka s *rovera* na Zemlju** (bez *Mars Orbitera*) koristeći snagu Pythona i čari `asyncio` biblioteke. Nadzorni centar na Zemlji prikuplja i obrađuje očitanja bez slanja odgovora natrag u svemir.

---

**2.1 (4 boda)** Napišite korutinu `get_rover_data(rover_name: str) -> dict` koja vraća jedno **očitanje** kao rječnik.

- `rover_name` – ime *rovera* iz argumenta (`"Curiosity"` ili `"Perseverance"`).
- `timestamp` – vrijeme nastanka očitanja (`datetime.now().isoformat()`).
- `temperature` – slučajna temperatura od −80 do 0 °C (`random.uniform`).
- `wind_speed` – slučajna brzina vjetra od 0 do 20 m/s (`random.uniform`).
- `alien_signal` – `True` s vjerojatnošću od 20 %, inače `False`.

**Osnovno kašnjenje (0,6–2,5 s).** Na početku svakog poziva izračunajte `osnovno_kasnjenje = 0.5 + random.uniform(0.1, 2)` i asinkrono pričekajte toliko sekundi.

| Parametar (u sekundama) | Značenje |
| --- | --- |
| `ROK_DOHVATA = 4.5` | Najdulje čekanje očitanja jednog *rovera* od početka poziva, uključujući osnovno kašnjenje i sva ponavljanja. Ako dohvat počne u trenutku 5 s, rok istječe u trenutku 9,5 s. |
| `RAZMAK_CIKLUSA = 5` | Vrijeme između početaka dvaju ciklusa. |
| `TRAJANJE_SIMULACIJE = 30` | Vrijeme od početka simulacije do redovnog završetka. |
| `KORAK_ODGODE = 0.5` | Početna odgoda prije ponovnog slanja i iznos za koji se ona povećava. |

**2.2 (6 bodova)** U korutini `main()` pokrenite prvi ciklus odmah, a svaki sljedeći nakon `RAZMAK_CIKLUSA` sekundi od početka prethodnog. Sa zadanim vrijednostima vremena početka su **t ∈ {0, 5, 10, 15, 20, 25} s**.

- **U svakom ciklusu** istodobno pokrenite `get_rover_data("Curiosity")` i `get_rover_data("Perseverance")`. Svako očitanje spremite čim stigne, zajedno s brojem ciklusa.
- Čim završe oba dohvata (za svaki je stiglo očitanje ili je istekao rok), ispišite broj ciklusa, prosječnu temperaturu, prosječnu brzinu vjetra i je li barem jedan *rover* prijavio signal. Računajte samo s pristiglim očitanjima. Ako ih nema, uz broj ciklusa ispišite `nema podataka`. Sljedeći ciklus pokrenite u planiranom trenutku.
- Kad istekne `TRAJANJE_SIMULACIJE`, ispišite sva spremljena očitanja.

```python
async def main():
    for ciklus, t in enumerate(range(0, TRAJANJE_SIMULACIJE, RAZMAK_CIKLUSA), start=1):
        ...  # U trenutku t pokrenite oba dohvata i obradite očitanja.
    ...  # Na kraju simulacije ispišite spremljena očitanja.
```

**2.3 (ukupno 7 bodova)** Proširite simulaciju tako da obradi kvar *rovera*, smetnju pri slanju i istek roka. Ako na Zemlji postoje stotine razloga zbog kojih komunikacija može zakazati, u svemiru ih je na tisuće.

- **2.3.1 (1 bod)** U svakom pozivu `get_rover_data` jednom provjerite je li se *rover* zaglavio (vjerojatnost 30 %). Ako jest, podignite iznimku `ConnectionError` s porukom `"Rover <rover_name> nije uspio poslati podatke i treba hitnu pomoć Zemlje."`
- **2.3.2 (1 bod)** Ako se *rover* nije zaglavio, pripremite jedan rječnik s očitanjem. Pri svakom pokušaju slanja ponovno pozovite `random.random()`. Ako je rezultat manji od `0.5`, kozmičke zrake omele su slanje. Inače vratite očitanje.
- **2.3.3 (5 bodova)** Unutar istog poziva `get_rover_data` ponavljajte samo pokušaj slanja. Ograničite ukupno trajanje poziva na `ROK_DOHVATA`.
  - **Smetnja.** Asinkrono pričekajte `KORAK_ODGODE` pa ponovno pokušajte poslati **isto očitanje**. Za svako sljedeće ponavljanje tog očitanja povećajte odgodu za `KORAK_ODGODE` (linearni *backoff*).
  - **Istek roka.** Prekinite samo dohvat kojem je istekao rok i ispišite `"Dohvat podataka od rovera <rover_name> je preskočen zbog vremenskog ograničenja."` Nastavite simulaciju prema rasporedu.
  - **`ConnectionError`.** Odmah prekinite cijelu simulaciju. Otkažite preostale dohvate i pričekajte da završe. Ispišite `"My battery is low and it's getting dark"` i sva dotad spremljena očitanja, uključujući ona iz prekinutog ciklusa. Ako ih nema, ispišite `nema podataka`.

**Napomena za testiranje.** Za provjeru svih šest ciklusa i ispisa statistike možete privremeno postaviti vjerojatnost da se *rover* zaglavi na **0 %**. Za predaju je vratite na **30 %**.
