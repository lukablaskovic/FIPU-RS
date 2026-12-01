### _FIPU: rs-mid_ - Službeni šalabahter

**Moduli `random` i `datetime`**

```python
import random
from datetime import datetime, timedelta

random.random()  # broj iz intervala [0, 1)
random.randint(a, b)  # cijeli broj od a do b, uključivo
random.uniform(a, b)  # slučajni realni broj
random.choice(popis)  # jedan slučajni element
random.choices(popis, weights=tezine, k=n)  # n odabira s vraćanjem
sad = datetime.now()  # trenutačni datum i vrijeme
datum = datetime.fromisoformat(tekst)  # datum iz ISO zapisa
datum.timestamp()  # sekunde od Unix epohe
datum + timedelta(days=1)  # dodaj jedan dan
datum - sad  # razlika kao timedelta
```

**Funkcije višeg reda i druge korisne funkcije**

```python
lambda a, b: a + b  # anonimna funkcija
lambda x: x if x >= 0 else -x  # uvjetni izraz
map(fn, elementi)  # primijeni fn na svaki element
filter(uvjet, elementi)  # zadrži elemente koji zadovoljavaju uvjet
any(elementi)  # barem jedan istinit element
all(elementi)  # svi elementi istiniti
sorted(elementi, key=fn, reverse=True)  # silazno prema fn
sum(elementi)  # zbroj elemenata
min(elementi, key=fn)  # element s najmanjim fn(x)
max(elementi, key=fn)  # element s najvećim fn(x)
```

**Comprehension sintaksa**

```python
[f(x) for x in elementi]  # izgradi listu
[f(x) for x in elementi if uvjet(x)]  # filtriraj pa primijeni f
[a(x) if uvjet(x) else b(x) for x in elementi]  # odaberi izraz za svaki x
[(x, y) for x in prvi for y in drugi]  # svi parovi
{k: v for k, v in zip(kljucevi, vrijednosti)}  # upari ključeve i vrijednosti
{k: f(v) for k, v in podaci.items() if uvjet(v)}  # filtriraj stavke rječnika
```

**Klase i objekti**

```python
class Uredaj:  # definicija klase
    def __init__(self, oznaka):  # konstruktor
        self.oznaka = oznaka  # atribut objekta
    def opis(self):  # metoda
        return self.oznaka

class Kamera(Uredaj):  # nasljeđivanje
    def __init__(self, oznaka, grad):
        super().__init__(oznaka)  # pozovi konstruktor nadklase
        self.grad = grad

kamera = Kamera("K1", "Pula")  # stvori objekt
kamera.opis()  # pozovi metodu
```

<div style="page-break-before: always;"></div>

**asyncio**

```python
async def korutina(*args): ...  # Definicija korutine
asyncio.run(korutina())  # Pokretanje korutine u novoj petlji
asyncio.get_running_loop()  # Dohvat aktivne petlje
await korutina()  # Čekanje na rezultat korutine
await asyncio.sleep(sekunde)  # Čekanje bez blokiranja petlje
task = asyncio.create_task(korutina())  # Raspoređivanje novog zadatka
await task  # Čekanje na rezultat zadatka
await asyncio.gather(*zadaci, return_exceptions=False)  # Rezultati redom predaje
for z in asyncio.as_completed(zadaci): await z  # Obrada redom završetka
try: await asyncio.wait_for(zadatak, timeout=sekunde)  # Vremensko ograničenje zadatka
except asyncio.TimeoutError: ...  # Obrada isteka vremena
sem = asyncio.Semaphore(n)  # Najviše n istodobnih pristupa
async with sem: ...  # Zauzimanje i otpuštanje mjesta
```

```python
import asyncio, time

async def posao(x):  # definicija korutine
    await asyncio.sleep(1)  # čekanje bez blokiranja petlje
    return x

async def main():
    task = asyncio.create_task(posao(1))  # rasporedi zadatak
    rezultat = await task  # pričekaj rezultat
    zadaci = [asyncio.create_task(posao(x)) for x in elementi]
    for z in asyncio.as_completed(zadaci):  # redoslijed završetka
        rezultat = await z
    r = await asyncio.gather(*zadaci, return_exceptions=True)  # iznimke u rezultatima

asyncio.run(main())  # pokreni petlju događaja
```

**aiohttp.ClientSession**

```python
async with aiohttp.ClientSession() as session:  # otvori sesiju
    async with session.get(url, params=parametri) as r:  # GET s URL parametrima
        status = r.status  # HTTP status
        r.raise_for_status()  # iznimka za HTTP pogrešku
        podaci = await r.json()  # učitaj JSON
    async with session.post(url, json=podaci) as r:  # POST s JSON tijelom
        tekst = await r.text()  # učitaj tekst odgovora
```

**httpx.AsyncClient**

```python
async with httpx.AsyncClient() as client:  # otvori asinkroni klijent
    r = await client.get(url, params=parametri)  # GET s URL parametrima
    status = r.status_code  # HTTP status
    r.raise_for_status()  # provjeri status
    podaci = r.json()  # dekodiraj JSON bez await
    r = await client.post(url, json=podaci)  # POST s JSON tijelom
```

**Semaphore, timeout i retry/backoff**

```python
async def ponovi(fn, sem, pokusaji=3):  # zadano: tri pokušaja
    for i in range(pokusaji):
        try:
            async with sem:  # zauzmi mjesto do izlaska iz bloka
                return await asyncio.wait_for(fn(), timeout=2)  # timeout po pokušaju
        except asyncio.TimeoutError:  # istek vremena
            if i + 1 == pokusaji:  # zadnji pokušaj
                raise  # proslijedi iznimku
            await asyncio.sleep(2 ** i)  # odgoda: 1 s, 2 s…

sem = asyncio.Semaphore(3)  # najviše tri istodobna poziva
rezultati = await asyncio.gather(*(ponovi(fn, sem) for fn in pozivi))
```

**Mjerenje vremena**

```python
pocetak = time.perf_counter()  # početak mjerenja
await posao(1)  # pričekaj završetak
trajanje = time.perf_counter() - pocetak  # protekle sekunde
```

<footer style="float:right;">
    <i>FIPU: rs-mid</i> - Službeni šalabahter (30. 11. 2026.)
</footer>
