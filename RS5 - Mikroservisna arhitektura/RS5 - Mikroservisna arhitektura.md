# Raspodijeljeni sustavi ([RS - 273470](https://fipu.unipu.hr/fipu/predmet/rassus_a))

<img src="../images/RS-banner.png" alt="Raspodijeljeni sustavi (RS - 273470)" style="border-radius: 8px;">

**Nositelj**: doc. dr. sc. Nikola Tanković  
**Asistent**: Luka Blašković, mag. inf.

**Ustanova**: Sveučilište Jurja Dobrile u Puli, Fakultet informatike u Puli

<img src="../images/FIPU_UNIPU.png" style="width:40%; box-shadow: none !important; "></img>

# (5) Mikroservisna arhitektura

<img src="../rs-icons/RS_5.png" style="width:9%; border-radius: 8px; float:right;"></img>

<div style="float: clear; margin-right:5px;">

**Mikroservisna arhitektura** (_eng. microservice architecture_) predstavlja pristup dizajnu softvera u kojem se aplikacija razvija kao skup manjih, slabo povezanih servisa koje možemo neovisno isporučivati. Svaki servis djeluje kao zasebna cjelina zadužena za jasno definiranu funkcionalnost, a servisi međusobno komuniciraju putem mreže. U ovoj ćemo skripti na primjeru trgovine FIPU Webshop pratiti put jedne narudžbe od klijenta do servisa koji je obrađuju.

</div>
<br>

**🆙 Posljednje ažurirano: 16. 12. 2026.**

## Sadržaj

- [Raspodijeljeni sustavi (RS - 273470)](#raspodijeljeni-sustavi-rs---273470)
- [(5) Mikroservisna arhitektura](#5-mikroservisna-arhitektura)
  - [Sadržaj](#sadržaj)
- [1. Što je mikroservisna arhitektura?](#1-što-je-mikroservisna-arhitektura)
  - [1.1 Monolitna arhitektura](#11-monolitna-arhitektura)
  - [1.2 Mikroservisna arhitektura](#12-mikroservisna-arhitektura)
  - [1.3 Podjela prema poslovnim sposobnostima](#13-podjela-prema-poslovnim-sposobnostima)
    - [Gdje povući granicu servisa?](#gdje-povući-granicu-servisa)
- [2. Definiranje jednostavnog poslužitelja koristeći `aiohttp`](#2-definiranje-jednostavnog-poslužitelja-koristeći-aiohttp)
  - [2.1 Ponavljanje: `aiohttp` klijentska sesija](#21-ponavljanje-aiohttp-klijentska-sesija)
  - [2.2 `aiohttp.web` modul](#22-aiohttpweb-modul)
  - [2.3 Definiranje HTTP poslužiteljskih ruta (HTTP endpoints)](#23-definiranje-http-poslužiteljskih-ruta-http-endpoints)
    - [2.3.1 HTTP metode u `aiohttp.web` modulu](#231-http-metode-u-aiohttpweb-modulu)
      - [Automatsko ponovno pokretanje poslužitelja (hot/live reloading)](#automatsko-ponovno-pokretanje-poslužitelja-hotlive-reloading)
- [3. Service-to-Service komunikacija](#3-service-to-service-komunikacija)
  - [3.1 Klijent–poslužitelj (Client-Server)](#31-klijentposlužitelj-client-server)
    - [Kako pokrenuti više terminala u VS Code-u?](#kako-pokrenuti-više-terminala-u-vs-code-u)
  - [3.2 Klijent i servis unutar istog procesa](#32-klijent-i-servis-unutar-istog-procesa)
  - [3.3 Service-to-Service komunikacija](#33-service-to-service-komunikacija)
    - [Primjer 1 – _IzvještajServis_ i _KorisnikServis_](#primjer-1--izvještajservis-i-korisnikservis)
      - [servis_izvjestaj.py](#servis_izvjestajpy)
      - [servis_korisnik.py](#servis_korisnikpy)
    - [Primjer 2 – _IzvještajServis_ i _MonitoringServis_](#primjer-2--izvještajservis-i-monitoringservis)
      - [Provjera statusa na zahtjev klijenta](#provjera-statusa-na-zahtjev-klijenta)
      - [Periodička provjera statusa](#periodička-provjera-statusa)
    - [Primjer 3 – Usmjereni graf poziva](#primjer-3--usmjereni-graf-poziva)
  - [3.4 Primjer webshopa s tri mikroservisa](#34-primjer-webshopa-s-tri-mikroservisa)
- [4. Vlasništvo nad podacima u mikroservisima](#4-vlasništvo-nad-podacima-u-mikroservisima)
  - [4.1 Tri servisa, tri lokalne baze](#41-tri-servisa-tri-lokalne-baze)
    - [4.1.1 SQLite – instalacija i izrada baze](#411-sqlite--instalacija-i-izrada-baze)
      - [DB Browser for SQLite](#db-browser-for-sqlite)
    - [4.1.2 Sinkrona obrada zahtjeva](#412-sinkrona-obrada-zahtjeva)
  - [4.2 Koncepti: Slaba povezanost i samostalnost servisa](#42-koncepti-slaba-povezanost-i-samostalnost-servisa)
    - [Primjer – narudžba u aplikaciji za dostavu hrane](#primjer--narudžba-u-aplikaciji-za-dostavu-hrane)
    - [Zapamtite sljedeće pojmove kod mikroservisa:](#zapamtite-sljedeće-pojmove-kod-mikroservisa)
    - [4.2.1 Asinkrona obrada zahtjeva u webshopu](#421-asinkrona-obrada-zahtjeva-u-webshopu)
  - [4.3 Zadatak – nacrtajte proizvoljnu mikroservisnu arhitekturu](#43-zadatak--nacrtajte-proizvoljnu-mikroservisnu-arhitekturu)
- [5. Različiti protokoli u mikroservisnoj arhitekturi](#5-različiti-protokoli-u-mikroservisnoj-arhitekturi)
  - [5.1 HTTP(S)](#51-https)
  - [5.2 WebSockets](#52-websockets)
    - [5.2.1 WebSocket poslužitelj](#521-websocket-poslužitelj)
    - [5.2.2 WebSocket klijent](#522-websocket-klijent)
  - [5.3 API gateway](#53-api-gateway)
  - [5.4 FIPU Webshop – WebSocket, gRPC i API gateway](#54-fipu-webshop--websocket-grpc-i-api-gateway)
    - [5.4.1 gRPC ugovor](#541-grpc-ugovor)
    - [5.4.2 Tijek jedne kupnje](#542-tijek-jedne-kupnje)
    - [5.4.3 Pokretanje i demonstracija](#543-pokretanje-i-demonstracija)
  - [5.5 Usporedba HTTP-a, WebSocketa i gRPC-a](#55-usporedba-http-a-websocketa-i-grpc-a)
- [Samostalni zadatak za Vježbu 5](#samostalni-zadatak-za-vježbu-5)

<div class="page-break"></div>

# 1. Što je mikroservisna arhitektura?

Zamislite da trebate promijeniti način izračuna cijene proizvoda u katalogu. Koji dio aplikacije morate ponovo postaviti u produkciju da bi kupci vidjeli novu cijenu? Odgovor ovisi o tome kako ste poslovne cjeline grupirali u **jedinice isporuke**. Usporedimo dva načina organizacije iste trgovine.

## 1.1 Monolitna arhitektura

U **monolitnoj arhitekturi** (_eng. monolithic architecture_) aplikaciju isporučujemo kao jednu cjelinu. Poslužitelj trgovine može imati zasebne module za katalog, narudžbe i plaćanja. Kad modul za narudžbe treba cijenu proizvoda, može izravno pozvati funkciju iz modula kataloga unutar istog procesa. Kad objavimo izmijenjeni izračun cijene, u produkciju postavljamo novu verziju cijele poslužiteljske aplikacije.

Jednostavan primjer monolita je stolna aplikacija koja se izvršava na korisnikovu računalu. Prisjetite se, primjerice, aplikacija izrađenih pomoću Java Swinga ili WPF-a u kojima su korisničko sučelje, poslovna logika i pristup podacima objedinjeni u jednom programu. Sličnu odluku o tome što se isporučuje zajedno možemo prepoznati i u softverskim rješenjima koja ste dosad razvijali na kolegijima.

- Na [Programskom inženjerstvu](https://github.com/azuzic/FIPU-PI) aplikaciju smo razvijali u JavaScriptu koristeći Vue.js, a Firebase smo izravno integrirali za autentifikaciju korisnika i pohranu podataka. Mi smo isporučivali klijentsku aplikaciju kao jednu cjelinu, dok je za rad tih udaljenih usluga bio zadužen njihov pružatelj. Odatle možemo zaključiti gdje završava odgovornost našeg tima, ali iz toga kako pozivamo Firebase ne možemo zaključiti kako je on interno organiziran.
- Na kolegiju [Web aplikacije](https://github.com/lukablaskovic/FIPU-WA) razvijali smo i **poslužiteljsku stranu aplikacije**. Rute, poslovna logika i pristup podacima mogli su biti raspoređeni u više datoteka. Dok god smo te module zajedno isporučivali kao jednu poslužiteljsku aplikaciju, taj je dio sustava bio monolit, čak i kad je baza bila na udaljenom poslužitelju.

Takav pristup ima praktičnu prednost. Kada kupac prijavi pogrešan iznos narudžbe, u jednom procesu možemo pratiti pozive od zaprimanja zahtjeva do izračuna cijene. Kako rastu aplikacija i razvojni tim, javljaju se i pitanja koja ste možda već susreli na projektu.

- _Što ako broj korisnika aplikacije naglo poraste, a postojeća infrastruktura ne može podnijeti opterećenje?_
- _Kako brzo i sigurno isporučiti nove verzije aplikacije korisnicima bez prekida u radu?_
- _Što ako nam zbog greške u obradi narudžbi „padne” cijeli poslužitelj pa se korisnici više ne mogu ni prijaviti?_

Monolit možemo pokrenuti u više primjeraka i tako raspodijeliti opterećenje. Pritom svaki put pokrećemo cijelu poslužiteljsku aplikaciju, čak i kada kupci većinom samo pregledavaju katalog.

<img src="screenshots/monolithic_vs_microservice.png" alt="Lijevo su korisničko sučelje, poslovna logika i pristup podacima dio jedne aplikacije. Desno korisničko sučelje pristupa zasebnim servisima." width="80%">

> Slika 1. Pratite poslovnu logiku. Lijevo se njezini moduli isporučuju zajedno, a desno granica svakog servisa određuje što možemo zasebno isporučiti.

## 1.2 Mikroservisna arhitektura

Vratimo se sada promjeni cijene s početka poglavlja. Ako smo _KatalogServis_ izdvojili kao servis, tim zadužen za njega može promijeniti izračun cijene i objaviti novu verziju samo tog servisa. Što nam to omogućuje u praksi? Pogledajmo nekoliko **ključnih karakteristika mikroservisne arhitekture**.

- **Odvojeni procesi.** Servisi se obično izvršavaju kao odvojeni procesi. Poziv funkcije koji smo u monolitu mogli pratiti korak po korak sada prelazi granicu procesa. Primjerice, _NaručivanjeServis_ šalje servisu _KatalogServis_ HTTP zahtjev i čeka odgovor s cijenom proizvoda.
- **Dogovoreno programsko sučelje** (_eng. application programming interface_, API). _NaručivanjeServis_ mora znati kako zatražiti cijenu i u kojem će je obliku dobiti. Dok god _KatalogServis_ poštuje taj dogovor, njegov tim može mijenjati unutarnju organizaciju koda. Svaki servis može koristiti različite tehnologije, programske jezike ili baze podataka, ovisno o tome što najbolje odgovara njegovim potrebama.
- **Neovisan razvoj, testiranje i isporuka.** Kad tim dovrši promjenu u servisu _KatalogServis_, može pokrenuti njegove testove, provjeriti poštuje li i nova verzija dogovoreno sučelje te je postaviti u produkciju. Ti se koraci često automatiziraju postupcima kontinuirane integracije i isporuke (_eng. continuous integration and continuous delivery_, CI/CD).

James Lewis i Martin Fowler još su 2014. opisali kako su timovi takve prakse primjenjivali u stvarnim sustavima. Među ranim primjerima izdvojili su Netflix, gdje se sličan pristup razvoju servisa koristio za rad pri velikom opterećenju. [James Lewis i Martin Fowler, _Microservices_](https://martinfowler.com/articles/microservices.html)

<img src="screenshots/microservices-io-timovi-i-servisi.png" alt="Tri tima održavaju servise za narudžbe, dostavu i kupce. Unutar servisa za dostavu nalaze se i dostave i dostavljači." width="100%">

> Slika 2. U Richardsonovu primjeru isti tim održava pravila za dostave i dostavljače unutar servisa za dostavu. Jedan poslovni pojam može biti dio šire odgovornosti servisa. [Izvor: Chris Richardson, _Microservice Architecture pattern_](https://microservices.io/patterns/microservices.html)

Što se mijenja za klijenta? Na slici 3 mobilna aplikacija šalje zahtjev **pristupniku** (_eng. API gateway_), koji ga prosljeđuje odgovarajućem servisu. Korisnik preglednika pristupa mrežnoj aplikaciji (_Storefront WebApp_), koja i sama poziva servise. U oba slučaja stanje zaliha dohvaća se preko sučelja servisa za zalihe. Taj servis upravlja svojom bazom i može promijeniti način pohrane bez promjena u klijentu.

Pristupnik (_eng. API gateway_) je u mikroservisnoj arhitekturi posrednik između klijenata i mikroservisa. Radi se o poslužitelju koji prima zahtjeve od klijenata, prosljeđuje ih odgovarajućim mikroservisima i vraća njihove odgovore natrag klijentima. Pristupnik može obavljati različite funkcije, uključujući:

- **Usmjeravanje zahtjeva**: Pristupnik analizira dolazne zahtjeve i prosljeđuje ih odgovarajućim mikroservisima na temelju putanje, metode ili drugih kriterija.
- **Agregacija odgovora**: Ako klijent zahtijeva podatke iz više mikroservisa, pristupnik može kombinirati te odgovore u jedan odgovor prije nego što ga pošalje natrag klijentu.
- **Sigurnost i autentifikacija**: Pristupnik može provoditi autentifikaciju i autorizaciju, osiguravajući da samo ovlašteni korisnici mogu pristupiti određenim mikroservisima.
- **Ograničavanje opterećenja i keširanje**: Pristupnik može implementirati mehanizme za ograničavanje broja zahtjeva (rate limiting) i keširanje odgovora kako bi poboljšao performanse i smanjio opterećenje mikroservisa.

Često korišteni pristupnici uključuju:

- NGINX
- Kong
- Zuul
- Traefik
- AWS API Gateway
- GCP Apigee
- Azure API Management

<img src="screenshots/microservices-io-trgovina.png" alt="Mobilna aplikacija preko pristupnika, a preglednik preko mrežne aplikacije pristupaju servisima za račune, zalihe i otpremu. Svaki servis pristupa vlastitoj bazi." width="75%">

> Slika 3. Dva puta do istih poslovnih podataka u internetskoj trgovini. Pratite oba puta do servisa za zalihe (_Inventory Service_) i njegove baze. [Izvor: Chris Richardson, _Microservice Architecture pattern_](https://microservices.io/patterns/microservices.html)

## 1.3 Podjela prema poslovnim sposobnostima

Kako smo za FIPU Webshop odabrali baš _KatalogServis_, _NaručivanjeServis_ i _PlaćanjeServis_? Krenimo od toga što trgovina mora moći učiniti za kupca. **Poslovna sposobnost** (_eng. business capability_) opisuje što organizacija može učiniti kako bi ostvarila poslovni cilj. Primjerice, trgovina mora moći prihvatiti narudžbu čak i ako se način naručivanja s vremenom promijeni. Takve su sposobnosti često dovoljno stabilne da prema njima odredimo početne granice servisa. [Chris Richardson, _Decompose by business capability_](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html)

U našoj trgovini kupnju podržavaju tri poslovne sposobnosti.

- **Upravljanje katalogom proizvoda.** _KatalogServis_ vodi nazive i aktualne cijene proizvoda. Odgovara na pitanje „Koliko ova tipkovnica danas košta?”
- **Obrada narudžbi.** _NaručivanjeServis_ bilježi što je kupac naručio, u kojoj količini i po kojoj cijeni. Iz tog se zapisa može očitati iznos narudžbe i nakon promjene cijene u katalogu.
- **Obrada plaćanja.** _PlaćanjeServis_ evidentira plaćanje i prati njegov status. Tako možemo utvrditi čeka li kupac još potvrdu ili je narudžba plaćena.

Kad istražujete nepoznatu domenu, pratite jedan stvarni poslovni postupak. Primjerice, pitajte osobu koja priprema paket kako zna koji artikl treba poslati, a osobu koja vodi skladište kada taj artikl prestaje biti dostupan drugim kupcima. Odgovori otkrivaju dvije moguće sposobnosti veće trgovine, **upravljanje otpremom** i **upravljanje zalihama**, iako obje rade s istim proizvodom.

### Gdje povući granicu servisa?

Predloženu podjelu provjerite na jednoj promjeni poslovnog pravila. Recimo da nakon određenog roka kupac više ne smije otkazati narudžbu. Ako jedan servis računa rok, a drugi odlučuje je li otkazivanje dopušteno, promjena istog pravila može zahtijevati usklađivanje dvaju timova. Dijelove pravila koji se mijenjaju iz istog razloga ima smisla držati zajedno (_eng. common closure principle_). U ovom bi primjeru tim zadužen za _NaručivanjeServis_ mogao i izmijeniti i testirati cijelo pravilo unutar svojeg servisa.

Ako kupci često pregledavaju proizvode, a rijetko ih naručuju, pokretanjem dodatnih primjeraka servisa _KatalogServis_ možemo povećati kapacitet upravo tamo gdje nastaje opterećenje. S druge strane, ako _NaručivanjeServis_ za svaku novu narudžbu mora pričekati odgovor servisa _KatalogServis_, kupac čeka i taj mrežni poziv. Kad odgovor izostane, _NaručivanjeServis_ mora odlučiti može li nastaviti obradu.

Pogledajmo i što se događa kad dva kupca istodobno pokušaju kupiti posljednju tipkovnicu. Ako isti servis vodi zalihu i rezervacije, provjeru dostupnosti i rezervaciju može obaviti u jednoj lokalnoj transakciji. Ako ih razdvojimo, moramo dogovoriti što će se dogoditi kada jedan servis zabilježi svoj dio promjene, a drugi to ne uspije.

Ipak, ne treba pretjerivati i svaki mali dio aplikacije pretvarati u zaseban mikroservis. Razvoj aplikacije oko mikroservisa često zahtijeva dodatne **početne troškove** i više rada oko postavljanja infrastrukture, automatizacije i nadzora. Ako ista dva modula uvijek mijenjamo zajedno i za njih je odgovoran isti mali tim, sasvim je razumno zadržati ih u istoj aplikaciji.

<div class="page-break"></div>

# 2. Definiranje jednostavnog poslužitelja koristeći `aiohttp`

Kako bi drugi proces mogao poslati zahtjev našem servisu, izložit ćemo njegove operacije preko HTTP-a. U tu ćemo svrhu u Pythonu izraditi asinkroni HTTP poslužitelj pomoću biblioteke `aiohttp`.

<img src="https://github.com/lukablaskovic/FIPU-RS/blob/main/RS5%20-%20Mikroservisna%20arhitektura/screenshots/microservices-w-exposed-http.png?raw=true" style="width:70%;"></img>

> Slika 4. Put HTTP zahtjeva od preglednika do jednog od dvaju mikroservisa.

- **Klijent** je na slici web preglednik. Kada kupac otvori stranicu proizvoda, preglednik šalje zahtjev za podacima o tom proizvodu.
- **HTTP** je protokol kojim se razmjenjuju zahtjevi i odgovori. Na slici se koristi na obje veze, između preglednika i pristupnika te između pristupnika i odabranog servisa.
- **Pristupnik** (_eng. API gateway_) zajednička je ulazna točka za oba servisa. Prema putanji zahtjeva odabire servis A ili B, prosljeđuje mu zahtjev i vraća njegov odgovor klijentu.
- **Mikroservis** obrađuje zahtjev iz svojeg područja odgovornosti. Primjerice, ako je servis A zadužen za katalog, u svojoj bazi pronalazi traženi proizvod i vraća njegove podatke.

U prvoj vježbi klijent će se izravno povezati s poslužiteljem. Zajednički pristupnik uvest ćemo u šestom poglavlju.

## 2.1 Ponavljanje: `aiohttp` klijentska sesija

Do sada smo koristili `aiohttp` biblioteku prvenstveno kroz `ClientSession` klasu za slanje asinkronih HTTP zahtjeva prema vanjskim servisima. Ovdje smo na neki način definirali HTTP klijenta unutar Pythona koji komunicira s vanjskim servisom - npr. CatFact ili JSONPlaceholder servisom u _Cloudu_.

**Klijent** je program ili komponenta koja inicira komunikaciju s poslužiteljem kako bi zatražio određene resurse ili usluge. U kontekstu web aplikacija, klijent je obično web preglednik ili aplikacija koja šalje HTTP zahtjeve prema web poslužitelju. U kontekstu mikroservise arhitekture, **klijent može biti bilo koji mikroservis koji šalje zahtjeve prema drugom mikroservisu** (eng. [service-to-service communication](https://learn.microsoft.com/en-us/dotnet/architecture/cloud-native/service-to-service-communication)).

Međutim, `aiohttp` je također odličan alat za izgradnju _lightweight_ HTTP poslužitelja, direktno unutar Python aplikacije, to radimo kroz tzv. [Server API](https://docs.aiohttp.org/en/stable/web.html).

> Zašto _lightweight_? Zato što `aiohttp` nije memorijski i implementacijski "težak" okvir poput npr. **Django**, **Flask** ili **FastAPI**. `aiohttp` pruža osnovne alate potrebne za razvoj asinkronih HTTP poslužitelja, ali ne dolazi s dodatnim slojevima apstrakcije ili funkcionalnostima koje su često prisutne u većim web okvirima. To znači da programer ima veću kontrolu nad implementacijom i može prilagoditi poslužitelj prema specifičnim potrebama aplikacije, ali također zahtijeva više ručnog rada i razumijevanja osnovnih principa web razvoja.

Prisjetimo se kako definirati **klijentsku sesiju** u `aiohttp`:

```python
# examples/2.1/http_klijent.py
import asyncio

import aiohttp

URL = "http://localhost:8080/"


async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get(URL) as odgovor:
            print(odgovor.status)


asyncio.run(main())
```

Primjer je u datoteci [`http_klijent.py`](examples/2.1/http_klijent.py). Kad pokrenete poslužitelj iz 2.3.1, isprobajte `python3 http_klijent.py` iz mape `examples/2.1`.

## 2.2 `aiohttp.web` modul

Kako bi implementirali **poslužitelj** koristeći `aiohttp`, koristimo `aiohttp.web` modul. Ovaj modul pruža sve potrebne alate za definiranje ruta (_endpointa_), obradu zahtjeva i slanje odgovora kroz HTTP protokol.

U kontekstu mikroservisne arhitekture, poslužitelj je komponenta koja zaprima zahtjeve od drugih mikroservisa, obrađuje ih i vraća odgovore. Zbog prirode mikroservisa, svaki mikroservis trebao bi imati neki oblik programskog sučelja koji "otvara vrata njegovih funkcionalnosti prema vanjskom svijetu".

Bilo da se radi o komunikaciji putem HTTP-a (primjerice korištenjem programskih okvira i biblioteka kao što su Express.js, FastAPI, aiohttp ili Spring Boot), gRPC-a ili nekog drugog komunikacijskog mehanizma, poslužitelj je ključna komponenta koja omogućuje izravnu komunikaciju između različitih mikroservisa.

> Zapamti: Možemo zamisliti poslužitelj kao **tehničku implementaciju komunikacijskog sučelja mikroservisa**, dok je mikroservis sama konceptualna jedinica koja obavlja određenu poslovnu (ili strogo tehničku) funkcionalnost.

Modul nije potrebno naknadno instalirati, već je uključen u `aiohttp` paketu.

```python
# Primjer: examples/2.2/http_posluzitelj.py
from aiohttp import web
```

Ključna komponenta `aiohttp.web` modula je `Application` klasa, koja definira glavnu aplikaciju (**poslužitelj**).

```python
# Primjer: examples/2.2/http_posluzitelj.py
app = web.Application() # u varijablu app pohranjujemo instancu Application klase
```

Da bi pokrenuli poslužitelj, nije dovoljno samo pokrenuti Python skriptu, već moramo definirati na kojoj **adresi** i **portu** će poslužitelj slušati HTTP dolazne zahtjeve.

Poslužitelj pokrećemo pozivom metode `web.run_app()`:

**Sintaksa:**

```python
# Primjer: examples/2.2/http_posluzitelj.py
web.run_app(app, host, port)
```

- `app` - instanca `Application` klase koju želimo pokrenuti
- `host` - adresa na kojoj će poslužitelj slušati (default: `'localhost'`)
- `port` - port na kojem će poslužitelj slušati (npr. `8080`)

_Primjer pokretanja poslužitelja na adresi_ `localhost` i portu `8080`:

```python
# examples/2.2/http_posluzitelj.py
from aiohttp import web

app = web.Application()

web.run_app(app, host='localhost', port=8080)
```

> Podsjetnik: `localhost` je posebna mrežna adresa koja se koristi za usmjeravanje prometa natrag na isti uređaj s kojeg je zahtjev poslan.
> To znači da kada aplikacija ili usluga koristi `localhost`, ona "komunicira sa sobom", tj. s istim računalom na kojem se izvršava. `localhost` se obično prevodi na IP adresu `127.0.0.1` za IPv4 ili `::1` za IPv6.

Ako je sve ispravno konfigurirano, poslužitelj će se pokrenuti i vidjet ćete ispis u terminalu:

```
======== Running on http://localhost:8080 ========
(Press CTRL+C to quit)
```

Pokrenite [`http_posluzitelj.py`](examples/2.2/http_posluzitelj.py) naredbom `python3 http_posluzitelj.py` iz mape `examples/2.2`. Na adresi `http://localhost:8080/` poslužitelj odgovara statusom `404 Not Found` jer još nema registriranih ruta.

> Za **HTTP klijent unutar terminala** preporuka je koristiti [curl](https://curl.se/).
> Kao **Desktop** ili **Web aplikaciju** preporuka je koristiti [Postman](https://www.postman.com/) ili [Insomnia](https://insomnia.rest/), međutim ima ih još mnogo.
> Praktično je i preporuka koristiti neku od **VS Code HTTP klijent ekstenzija**, primjerice [Thunder Client](https://www.thunderclient.com/) ili [REST Client](https://marketplace.visualstudio.com/items?itemName=humao.rest-client).

Pošaljite zahtjev jednim od navedenih alata pa zaustavite poslužitelj s `Ctrl+C` prije pokretanja primjera s rutama.

<div class="page-break"></div>

## 2.3 Definiranje HTTP poslužiteljskih ruta (HTTP endpoints)

Da bi poslužitelj bio funkcionalan i mogao obrađivati dolazne zahtjeve, potrebno je definirati rute (_eng. route/endpoint_) koje će poslužitelj opsluživati (_eng. serve_). **Ruta** predstavlja URL putanju putem koje se pristupa određenom **resursu** ili funkcionalnosti.

Ako još niste, preporučuje se da se prisjetite osnova HTTP protokola (skripta RS4) kako biste bolje razumjeli ostatak skripte.

### 2.3.1 HTTP metode u `aiohttp.web` modulu

**Handler funkcija** je korutina koja prima HTTP zahtjev kao argument `request` i vraća HTTP odgovor klijentu.

```python
# Primjer: examples/2.3.1/http_rute.py
async def handler_function(request):
    return web.Response(text="Pozdrav!")
```

Poslužitelj bira _handler_ prema **HTTP metodi i putanji**. Primjerice, na putanji `/korisnici` metoda GET dohvaća korisnike, a POST dodaje novog korisnika. U tablici su primjeri zahtjeva redom kojim ih možete isprobati.

| Metoda i putanja      | Tijelo zahtjeva (JSON)                 | Što klijent dobiva                           |
| --------------------- | -------------------------------------- | -------------------------------------------- |
| `GET /`               | —                                      | `200` i tekst pozdrava                       |
| `POST /`              | `{"ime": "Ivo"}`                       | `200` i isti JSON koji je poslao             |
| `GET /korisnici`      | —                                      | `200` i popis korisnika s njihovim ID-jevima |
| `POST /korisnici`     | `{"ime": "Ana", "grad": "Pula"}`       | `201` i novog korisnika s ID-jem 2           |
| `PUT /korisnici/2`    | `{"ime": "Ana Marić", "grad": "Pula"}` | `200` i cijeli zamijenjeni zapis             |
| `PATCH /korisnici/2`  | `{"grad": "Rijeka"}`                   | `200` i zapis s novim gradom i istim imenom  |
| `DELETE /korisnici/2` | —                                      | `204` bez tijela odgovora                    |

Poslužitelj iz datoteke [`http_rute.py`](examples/2.3.1/http_rute.py) čuva korisnike u memoriji. Nakon ponovnog pokretanja opet sadrži samo Ivu.

```python
# examples/2.3.1/http_rute.py
from itertools import count
from aiohttp import web

korisnici = {"1": {"ime": "Ivo", "grad": "Pula"}}
novi_id = count(2)

async def pozdrav(request):
    return web.Response(text="Pozdrav Raspodijeljeni sustavi!")

async def ponovi(request):
    return web.json_response(await request.json())

async def popis(request):
    return web.json_response(korisnici)

async def dodaj(request):
    podaci = await request.json()
    id_ = str(next(novi_id))
    korisnici[id_] = podaci
    return web.json_response({id_: podaci}, status=201)

async def promijeni(request):
    id_ = request.match_info["id"]
    if id_ not in korisnici:
        raise web.HTTPNotFound()
    if request.method == "DELETE":
        del korisnici[id_]
        return web.Response(status=204)

    podaci = await request.json()
    if request.method == "PUT":
        korisnici[id_] = podaci
    else:  # PATCH mijenja samo poslana polja
        korisnici[id_].update(podaci)
    return web.json_response(korisnici[id_])

app = web.Application()
app.add_routes([
    web.get("/", pozdrav),
    web.post("/", ponovi),
    web.get("/korisnici", popis),
    web.post("/korisnici", dodaj),
    web.put("/korisnici/{id}", promijeni),
    web.patch("/korisnici/{id}", promijeni),
    web.delete("/korisnici/{id}", promijeni),
])
web.run_app(app, host="localhost", port=8080)
```

| Izraz u handleru           | Uloga                                                                                   |
| -------------------------- | --------------------------------------------------------------------------------------- |
| `request.method`           | Vraća HTTP metodu, npr. `"PATCH"`.                                                      |
| `request.match_info["id"]` | Čita dio putanje označen s `{id}`. Za `/korisnici/2` vraća niz `"2"`.                   |
| `await request.json()`     | Čita tijelo zahtjeva i pretvara poslani JSON objekt u Pythonov rječnik.                 |
| `web.Response(text=...)`   | Vraća tekstualni odgovor.                                                               |
| `web.json_response(...)`   | Pretvara Pythonov objekt u JSON i postavlja zaglavlje `Content-Type: application/json`. |

Iz mape `examples/2.3.1` pokrenite `python3 http_rute.py`. U drugom terminalu dodajte Anu pa dohvatite popis kako biste provjerili je li spremljena. Opcija `-i` prikazuje i status odgovora.

```bash
→ curl -i -X POST http://localhost:8080/korisnici -H 'Content-Type: application/json' -d '{"ime": "Ana", "grad": "Pula"}'
→ curl -i http://localhost:8080/korisnici
```

#### Automatsko ponovno pokretanje poslužitelja (hot/live reloading)

Nakon izmjene kôda potrebno je ponovno pokrenuti poslužitelj. Tijekom razvoja možete koristiti alat za **automatsko ponovno pokretanje poslužitelja**, tzv. _hot/live reloading_.

U tu svrhu, možete instalirati neki od sljedećih alata:

1. [Nodemon](https://nodemon.io/) - prvenstveno za Node.js aplikacije, ali može se koristiti i za Python. Nodemon se instalira u globalnom okruženju (flag `-g`) i pokreće se iz terminala.

```bash
→ npm install -g nodemon # slobodno instalirajte iz bilo koje terminal sesije
```

- ako ne radi, provjerite je li dodan u PATH globalnu varijablu i ponovno pokrenite VS Code/terminal
- naravno, potrebno je instalirati i [Node.js runtime](https://nodejs.org/en).

Pokretanje:

```bash
# examples/2.3.1/http_rute.py
→ nodemon --exec python http_rute.py
```

**ILI**

2. [aiohttp-devtools](https://github.com/aio-libs/aiohttp-devtools) - specifično za `aiohttp` aplikacije. Instalacija:

```bash
→ pip install aiohttp-devtools
```

Pokretanje:

```bash
# examples/2.3.1/http_rute.py
→ adev runserver http_rute.py
```

**ILI**

3. [watchfiles](https://github.com/samuelcolvin/watchfiles) - alat za praćenje promjena u datotekama. Instalacija:

```bash
→ pip install watchfiles
```

U direktoriju u kojem se nalazi `http_rute.py` pokrenite sljedeću naredbu. Poslužitelj će se ponovno pokrenuti kad izmijenite Python datoteku u tom direktoriju ili njegovim poddirektorijima.

```bash
# examples/2.3.1/http_rute.py
→ watchfiles "python http_rute.py"
```

Ili dodajemo filter na samo `.py` datoteke:

```bash
# examples/2.3.1/http_rute.py
→ watchfiles "python http_rute.py" --filter "*.py"

# ili

→ watchfiles --filter python "python http_rute.py"
```

Alat `watchfiles` je vrlo fleksibilan _general-purpose_ alat koji restartira bilo koji proces kad se promijeni datoteka u direktoriju. Možete ga koristiti i za praćenje promjena u drugim programskim jezicima, npr. JavaScript, TypeScript, Go, Rust itd.

<div class="page-break"></div>

# 3. Service-to-Service komunikacija

## 3.1 Klijent–poslužitelj (Client-Server)

<p align="center">
  <img src="screenshots/dva-python-procesa.png" alt="Dva Python procesa: klijent šalje GET /korisnici servisu KorisnikServis, a poslužitelj vraća HTTP 200 OK i popis korisnika u JSON formatu." width="90%">
</p>

> Slika 5. Klijent i _KorisnikServis_ u odvojenim Python procesima. Zahtjev `GET /korisnici` vraća popis korisnika u JSON formatu.

Kad iz terminala pošaljete zahtjev `GET /korisnici`, `curl` je klijent, a _KorisnikServis_ je poslužitelj. Otvorite [`servis_korisnik.py`](examples/3.3/primjer-1/servis_korisnik.py). Isti servis koristimo u 3.3, gdje mu se pridružuje _IzvještajServis_.

```python
# examples/3.3/primjer-1/servis_korisnik.py
from aiohttp import web

studenti = [
    {
        "id": 1,
        "ime": "Ivo",
        "ocjene": {"Raspodijeljeni sustavi": [4, 5], "Baze podataka": [3, 4, 4]},
    },
    {
        "id": 2,
        "ime": "Ana",
        "ocjene": {"Raspodijeljeni sustavi": [5, 5, 4], "Baze podataka": []},
    },
]


async def get_users(request):
    return web.json_response(studenti)


app = web.Application()
app.router.add_get("/korisnici", get_users)
web.run_app(app, host="localhost", port=8081)
```

U mapi `examples/3.3/primjer-1` pokrenite `python3 servis_korisnik.py`, a u drugom terminalu pošaljite zahtjev:

```bash
# Terminal — vanjski klijent
→ curl http://localhost:8081/korisnici
# [{"id": 1, "ime": "Ivo", "ocjene": {"Raspodijeljeni sustavi": [4, 5], "Baze podataka": [3, 4, 4]}}, {"id": 2, "ime": "Ana", "ocjene": {"Raspodijeljeni sustavi": [5, 5, 4], "Baze podataka": []}}]
```

#### Kako pokrenuti više terminala u VS Code-u?

1. Otvorite **Terminal** izbornik i odaberite **New Terminal**.
2. Kliknite na ikonu **+** u gornjem desnom kutu terminala da otvorite novi terminal ILI odaberite **Split Terminal** da podijelite postojeći terminal u dva dijela.

<p align="center">
  <img src="screenshots/vscode-podjela-terminala.png" alt="Dva usporedna terminala u VS Codeu. Strelice označavaju gumbe za otvaranje i podjelu terminala.">
</p>

> Slika 6. Dva usporedna terminala u VS Codeu. Strelice označavaju gumbe za otvaranje i podjelu terminala.

## 3.2 Klijent i servis unutar istog procesa

U procesu servisa _IzvještajServis_ jedna korutina šalje HTTP zahtjeve drugim servisima preko klijentske sesije (`aiohttp.ClientSession`), a druga obrađuje dolazne zahtjeve web poslužitelja (`aiohttp.web.Application`). Obje se izvršavaju na istom _event loopu_. Dok jedna čeka mrežni odgovor, druga može nastaviti s radom.

<p align="center">
  <img src="screenshots/proces-aiohttp.png" alt="Unutar jednog Python procesa isprekidana petlja sa strelicom okružuje dva pravokutnika. Plavi prikazuje korutinu za slanje zahtjeva, a zeleni korutinu za obradu dolaznih zahtjeva." width="90%">
</p>

> Slika 7. Isprekidana petlja prikazuje zajednički _event loop_ dviju korutina u procesu servisa _IzvještajServis_.

**`AppRunner`** je klasa iz modula `aiohttp.web` koja upravlja pokretanjem i gašenjem aplikacije `web.Application`. Koristimo je kad poslužitelj želimo pokrenuti iz korutine koja već radi unutar našeg _event loopa_.

Klasa `TCPSite` (`web.TCPSite`) određuje adresu i port na kojima će poslužitelj slušati.

**Sintaksa:**

```python
# Primjer: examples/3.2/primjer_apprunner.py
# AppRunner upravlja pripremom i gašenjem web aplikacije.
runner = web.AppRunner(app)
await runner.setup()

# TCPSite povezuje aplikaciju s adresom i TCP portom na kojima prima zahtjeve.
site = web.TCPSite(runner, host, port)
await site.start()
```

- `app` - instanca klase `web.Application` s definiranim rutama
- `runner` - instanca klase `web.AppRunner` pripremljena pozivom `await runner.setup()`
- `host` - adresa na kojoj poslužitelj sluša, npr. `"localhost"`
- `port` - broj TCP porta, npr. `8080`

U datoteci [`primjer_apprunner.py`](examples/3.2/primjer_apprunner.py) otvorit ćemo klijentsku sesiju i pokrenuti poslužitelj s jednom rutom za provjeru statusa:

```python
# examples/3.2/primjer_apprunner.py
import asyncio
from aiohttp import ClientSession, web

async def status(request):
    return web.json_response({"status": "aktivan"})

async def main():
    app = web.Application()
    app.router.add_get("/status", status)

    async with ClientSession() as session:
        runner = web.AppRunner(app)
        await runner.setup()  # Priprema aplikaciju za posluživanje zahtjeva.
        try:
            site = web.TCPSite(runner, "localhost", 8080)
            await site.start()  # Počinje slušati na zadanoj adresi i portu.
            await asyncio.Event().wait()  # Čeka prekid dok poslužitelj obrađuje zahtjeve.
        finally:
            await runner.cleanup()  # Zaustavlja poslužitelj i oslobađa njegove resurse.

asyncio.run(main())
```

Iz mape `examples/3.2` pokrenite `python3 primjer_apprunner.py`, a iz drugog terminala pošaljite `curl http://localhost:8080/status`.

- Poslužitelj vraća `{"status": "aktivan"}`.
- Zaustavite ga s `Ctrl+C` prije sljedećeg primjera, u kojem ćemo sesiju `session` upotrijebiti za slanje zahtjeva drugom servisu.

Kako ovo upamtiti? Zamislite da je `AppRunner` **poslužitelj** koji prima dolazne zahtjeve, a `ClientSession` **klijent** koji šalje odlazne zahtjeve. Oba se izvršavaju u istom _event loopu_.

`AppRunner/TCPSite` sintaksa se ponavlja, u nastavku template kod koji otvaramo unutar klijentske sesije:

```python
runner = web.AppRunner(app)
await runner.setup()
try:
    site = web.TCPSite(runner, "localhost", 8080)
    await site.start()
    await asyncio.Event().wait()
finally:
    await runner.cleanup()
```

> **Što se događa kada se `curl` spoji na port 8080?** Pozivom `await site.start()` naš poslužitelj počinje slušati na TCP portu 8080.
> TCP (_Transmission Control Protocol_) je protokol transportnog sloja mreže koji aplikacijama omogućuje pouzdan, dvosmjeran prijenos toka bajtova. Ako se dio podataka izgubi u prijenosu, TCP ga ponovno šalje i aplikaciji predaje bajtove **redoslijedom kojim su poslani**.

<p align="center">
  <img src="screenshots/tcp-veza.png" alt='SYN - klijent traži vezu. SYN + ACK - poslužitelj prihvaća i potvrđuje zahtjev. ACK - klijent potvrđuje odgovor. Zatim curl šalje GET /status. 200 OK - poslužitelj vraća {"status": "aktivan"}.' width="90%">
</p>

> Slika 8. Uspostava TCP veze u tri koraka (SYN, SYN + ACK, ACK) prije slanja HTTP zahtjeva `GET /status`.

**SYN** (_synchronize_) šalje početni redni broj pri uspostavi TCP veze.

**ACK** (_acknowledgment_) potvrđuje primitak i navodi sljedeći redni broj koji primatelj očekuje.

Prve tri strelice prikazuju uspostavu veze (_three-way handshake_), koju obavlja operacijski sustav. Zatim `curl` šalje bajtove HTTP zahtjeva. `aiohttp` iz njih čita metodu `GET` i putanju `/status`, poziva našu funkciju `status()` i šalje HTTP odgovor preko iste veze.

## 3.3 Service-to-Service komunikacija

### Primjer 1 – _IzvještajServis_ i _KorisnikServis_

U ovom su primjeru korisnici studenti. Kad klijent zatraži `GET /izvjestaj`, _IzvještajServis_ poziva `GET /korisnici` na portu 8081 i dohvaća studente s njihovim ocjenama. Za svakog studenta računa aritmetičku sredinu ocjena iz svakog kolegija i zaokružuje je na dvije decimale. Ako student iz kolegija još nema ocjena, u JSON odgovoru za taj kolegij stoji `null`.

<p align="center">
  <img src="screenshots/service-to-service.png" alt="Vanjski klijent (curl, web preglednik ili drugi HTTP klijent) može pozvati svaki od dvaju servisa koji rade u odvojenim Python procesima. Za izradu izvještaja klijentska sesija servisa IzvještajServis dohvaća popis korisnika od servisa KorisnikServis." width="90%">
</p>

> Slika 9. _IzvještajServis_ šalje zahtjev servisu _KorisnikServis_ kako bi izradio izvještaj za vanjskog klijenta.

#### servis_izvjestaj.py

> Za alternativu prosljeđivanju sesije pomoću funkcije `partial()` pogledajte [`servis_izvjestaj_globalsession.py`](examples/3.3/primjer-1/servis_izvjestaj_globalsession.py). U toj se inačici klijentska sesija otvara jednom, lokalno u korutini `main()`, i pohranjuje u `app[SESSION]`. Pri svakom zahtjevu `get_report()` dohvaća istu sesiju putem `request.app[SESSION]`.

```python
# examples/3.3/primjer-1/servis_izvjestaj.py
import asyncio
from functools import partial
from aiohttp import ClientSession, web

# korutina
async def get_report(request, session):
    async with session.get("http://localhost:8081/korisnici") as odgovor:
        odgovor.raise_for_status()
        studenti = await odgovor.json()
    izvjestaj = []
    for student in studenti:
        prosjeci = {}
        for kolegij, ocjene in student["ocjene"].items():
            prosjeci[kolegij] = round(sum(ocjene) / len(ocjene), 2) if ocjene else None
        izvjestaj.append({"id": student["id"], "ime": student["ime"], "prosjeci": prosjeci})
    return web.json_response(izvjestaj) # vraća rječnik studenata s prosjecima ocjena


async def main():
    async with ClientSession() as session:
        app = web.Application()
        app.router.add_get("/izvjestaj", partial(get_report, session=session))
        # AppRunner upravlja pokretanjem i gašenjem poslužitelja
        runner = web.AppRunner(app)
        # Priprema aplikaciju za obradu HTTP zahtjeva u aktivnom event loopu.
        await runner.setup()
        try:
            # TCPSite određuje na kojoj će adresi i TCP portu servis slušati.
            site = web.TCPSite(runner, "localhost", 8080)
            # Otvara port 8080. Dolazni GET /izvjestaj sada pokreće get_report().
            await site.start()

            # main() ovdje čeka prekid, a event loop za to vrijeme obrađuje zahtjeve.
            await asyncio.Event().wait()
        finally:
            # Pri gašenju prestaje prihvaćati nove veze i oslobađa resurse poslužitelja.
            await runner.cleanup()


asyncio.run(main())
```

#### servis_korisnik.py

_KorisnikServis_ iz primjera 3.1 vraća izvorne podatke. Svaki student ima rječnik `ocjene` u kojem je ključ naziv kolegija, a vrijednost popis ocjena.

```python
# examples/3.3/primjer-1/servis_korisnik.py
from aiohttp import web

studenti = [
    {
        "id": 1,
        "ime": "Ivo",
        "ocjene": {"Raspodijeljeni sustavi": [4, 5], "Baze podataka": [3, 4, 4]},
    },
    {
        "id": 2,
        "ime": "Ana",
        "ocjene": {"Raspodijeljeni sustavi": [5, 5, 4], "Baze podataka": []},
    },
]


async def get_users(request):
    return web.json_response(studenti)


app = web.Application()
app.router.add_get("/korisnici", get_users)
web.run_app(app, host="localhost", port=8081)
```

U dva terminala otvorite mapu [`examples/3.3/primjer-1`](examples/3.3/primjer-1). Prva naredba pokreće isti [_KorisnikServis_ iz 3.1](examples/3.3/primjer-1/servis_korisnik.py), a druga _IzvještajServis_. Ako _KorisnikServis_ već radi, dovoljno je pokrenuti _IzvještajServis_.

```bash
# examples/3.3/primjer-1/servis_korisnik.py
# Terminal 1
→ python3 servis_korisnik.py
```

```bash
# examples/3.3/primjer-1/servis_izvjestaj.py
# Terminal 2
→ python3 servis_izvjestaj.py
```

U trećem terminalu isprobajte oba zahtjeva s ilustracije:

```bash
# Terminal 3 — vanjski klijent
→ curl http://localhost:8081/korisnici
# [{"id": 1, "ime": "Ivo", "ocjene": {"Raspodijeljeni sustavi": [4, 5], "Baze podataka": [3, 4, 4]}}, {"id": 2, "ime": "Ana", "ocjene": {"Raspodijeljeni sustavi": [5, 5, 4], "Baze podataka": []}}]

→ curl http://localhost:8080/izvjestaj
# [{"id": 1, "ime": "Ivo", "prosjeci": {"Raspodijeljeni sustavi": 4.5, "Baze podataka": 3.67}}, {"id": 2, "ime": "Ana", "prosjeci": {"Raspodijeljeni sustavi": 4.67, "Baze podataka": null}}]
```

Zaustavite oba servisa s `Ctrl+C` kad završite ovaj primjer.

### Primjer 2 – _IzvještajServis_ i _MonitoringServis_

_IzvještajServis_ dohvaća status sustava slanjem zahtjeva `GET /status` prema _MonitoringServisu_ na portu 8081. U prvoj inačici provjeru pokreće klijent pozivom na `/health-check`, a u drugoj je _IzvještajServis_ pokreće svakih 30 sekundi.

#### Provjera statusa na zahtjev klijenta

Ako se takva provjera statusa želi izvesti na okidač klijenta, jednostavno možemo definirati klijentsku sesiju unutar handler funkcije koja obrađuje dolazni zahtjev, te ju zatvoriti nakon što je odgovor primljen. Dakle: `klijent -> _IzvještajServis_ -> _MonitoringServis_.`

U ovoj situaciji nemamo potrebu koristiti `AppRunner/TCPSite` sintaksu jer handler funkcija već radi unutar _event loopa_ poslužitelja. Otvorite [`servis_izvjestaj.py`](examples/3.3/primjer-2/na_zahtjev/servis_izvjestaj.py).

```python
# examples/3.3/primjer-2/na_zahtjev/servis_izvjestaj.py
from aiohttp import ClientSession, web

async def provjeri_status(request):
    async with ClientSession() as session:
        # šalje prema MonitoringServisu
        async with session.get("http://localhost:8081/status") as odgovor:
            odgovor.raise_for_status()
            status = await odgovor.json()
    return web.json_response(status)

app = web.Application()
app.router.add_get("/health-check", provjeri_status)
web.run_app(app, host="localhost", port=8080)
```

Za pokretanje poslužitelja dovoljan je `web.run_app()`. Kad stigne zahtjev na `/health-check`, aiohttp poziva korutinu `provjeri_status()` unutar _event loopa_ poslužitelja. U ovom primjeru svaki poziv rute otvara novu klijentsku sesiju, a `async with` zatvara je nakon čitanja odgovora.

Implementacija _MonitoringServisa_ nalazi se u datoteci [`servis_monitoring.py`](examples/3.3/primjer-2/servis_monitoring.py).

```python
# examples/3.3/primjer-2/servis_monitoring.py
from aiohttp import web


async def dohvati_status(request):
    return web.json_response({"status": "aktivan"}) # uvijek aktivan!


app = web.Application()
app.router.add_get("/status", dohvati_status)

if __name__ == "__main__":
    web.run_app(app, host="localhost", port=8081)
```

#### Periodička provjera statusa

Zamislite sada da _IzvještajServis_ treba provjeravati status sustava čak i kada nitko ne poziva `/health-check`. U toj izvedbi servis samostalno šalje zahtjeve prema _MonitoringServisu_ i pohranjuje rezultat posljednje provjere. Kad klijent pozove `/health-check`, dobiva već pohranjeni rezultat.

Periodičku inačicu pronaći ćete u datoteci [`servis_izvjestaj.py`](examples/3.3/primjer-2/periodicki/servis_izvjestaj.py). Pokrenite isti [_MonitoringServis_ iz prve inačice](examples/3.3/primjer-2/servis_monitoring.py).

Za ovaj je primjer praktičan `AppRunner`. Nakon `await site.start()` poslužitelj sluša na portu `8080`, a korutina `main()` može nastaviti izvršavanje i ući u petlju za periodičku provjeru statusa. Isti se obrazac može ostvariti i pomoću `web.run_app()` uz zaseban **pozadinski zadatak**.

```python
# examples/3.3/primjer-2/periodicki/servis_izvjestaj.py
import asyncio
from aiohttp import ClientError, ClientSession, ClientTimeout, web

async def dohvati_posljednji_status(request):
    stanje = request.app["stanje"]
    return web.json_response(stanje["posljednji_status"])


async def periodicki_provjeri_status(stanje):
    async with ClientSession(timeout=ClientTimeout(total=5)) as session:
        while True:
            try:
                async with session.get("http://localhost:8081/status") as odgovor:
                    odgovor.raise_for_status()
                    stanje["posljednji_status"] = await odgovor.json()
            except (ClientError, asyncio.TimeoutError):
                stanje["posljednji_status"] = {"status": "provjera nije uspjela"}

            await asyncio.sleep(30)


async def main():
    app = web.Application()
    stanje = {"posljednji_status": {"status": "čeka se prva provjera"}}
    app["stanje"] = stanje # u request.app pohranjujemo rječnik s posljednjim statusom
    app.router.add_get("/health-check", dohvati_posljednji_status)

    runner = web.AppRunner(app)
    await runner.setup()
    try:
        site = web.TCPSite(runner, "localhost", 8080)
        await site.start()
        await periodicki_provjeri_status(stanje)
    finally:
        await runner.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
```

**Nova sintaksa:**

```python
async with ClientSession(timeout=ClientTimeout(total=5)) as session:
```

- Klasa `ClientTimeout` omogućuje nam da postavimo maksimalno trajanje HTTP zahtjeva. Ako poslužitelj ne odgovori u zadanom vremenu, baca se iznimka `asyncio.TimeoutError`. U ovom primjeru timeout je postavljen na 5 sekundi.

```python
request.app["neka_varijabla"]
```

- `request.app` vraća referencu na instancu `web.Application` koja je pokrenula poslužitelj. U primjeru iznad pohranjujemo stanje posljednje provjere u rječnik `stanje`, a handler funkcija dohvaća ga iz `request.app`.
- `["neka_varijabla"]` je proizvoljan ključ rječnika.

```python
response.raise_for_status()
```

- metoda `raise_for_status()` provjerava statusni kod HTTP odgovora. Ako je statusni kod 4xx ili 5xx, baca se iznimka `aiohttp.ClientResponseError`. U primjeru iznad, ako _MonitoringServis_ ne radi, handler funkcija vraća `"provjera nije uspjela"`.

Za pokretanje periodičke provjere otvorite mapu [`examples/3.3/primjer-2`](examples/3.3/primjer-2) u terminalima.

```bash
# Terminal 1
→ python3 servis_monitoring.py
```

```bash
# Terminal 2
→ python3 periodicki/servis_izvjestaj.py
```

```bash
# Terminal 3
→ curl http://localhost:8080/health-check
```

### Primjer 3 – Usmjereni graf poziva

Svaki mikroservis ima klijentsku sesiju i web poslužitelj na vlastitom portu.

Strelice A → B, B → C i C → A čine **usmjereni ciklus** (_eng. directed cycle_).

> U teoriji grafova, usmjereni ciklus predstavlja neprazni usmjereni put koji počinje i završava u istom vrhu te prolazi bridovima samo u jednom smjeru.

Dodatna strelica A → C prikazuje izravni HTTP zahtjev koji servis A šalje servisu C na portu 8082. Svaka strelica predstavlja zaseban HTTP zahtjev, a odgovor se vraća klijentu koji ga je poslao.

<p align="center">
  <img src="screenshots/prsten-tri-mikroservisa.png" alt="Servisi A, B i C slušaju na portovima 8080, 8081 i 8082. Svaki ima klijentsku sesiju koja šalje zahtjev sljedećem servisu u ciklusu A → B → C → A. Sesija servisa A može poslati zahtjev i izravno poslužitelju C." width="95%">
</p>

> Slika 10. Usmjereni graf HTTP poziva među servisima A, B i C, s ciklusom A → B → C → A i izravnim pozivom A → C.

<div class="page-break"></div>

## 3.4 Primjer webshopa s tri mikroservisa

Kupac želi naručiti dvije tipkovnice. U webshopu _KatalogServis_ (`katalog_servis.py`) čuva nazive i cijene proizvoda, _NaručivanjeServis_ (`narucivanje_servis.py`) bilježi narudžbe, a _PlaćanjeServis_ (`placanje_servis.py`) obrađuje plaćanja i prati njihov status.

**Svaki servis radi u zasebnom procesu** i prima zahtjeve preko svojeg web poslužitelja. U webshopu _NaručivanjeServis_ klijentskom sesijom šalje `GET /proizvodi/7` servisu _KatalogServis_ i `POST /placanja` servisu _PlaćanjeServis_.

<p align="center">
  <img src="screenshots/webshop-http-klijent.png" alt="Webshop - tri mikroservisa. HTTP klijent dohvaća proizvod iz servisa KatalogServis, šalje narudžbu servisu NaručivanjeServis i provjerava status plaćanja. NaručivanjeServis šalje GET /proizvodi/7 servisu KatalogServis i POST /placanja servisu PlaćanjeServis." width="95%">
</p>

> Slika 11. HTTP pozivi u webshopu. Sva tri servisa imaju web poslužitelj, a klijentsku sesiju za pozive drugim servisima ima samo _NaručivanjeServis_.

| Vanjski klijent | HTTP Zahtjev                        | Primjer odgovora                                                           |
| --------------- | ----------------------------------- | -------------------------------------------------------------------------- |
| Web preglednik  | `http://localhost:8080/proizvodi/7` | `200 OK` · `{"id": 7, "naziv": "Tipkovnica", "cijena_eur": 40}`            |
| Postman         | `http://localhost:8081/narudzbe`    | `201 Created` · `{"narudzba_id": 42, "ukupno_eur": 80, "placanje_id": 91}` |
| curl            | `http://localhost:8082/placanja/91` | `200 OK` · `{"placanje_id": 91, "iznos_eur": 80, "status": "placeno"}`     |

**Što se dogodi između slanja narudžbe i odgovora u Postmanu?** Iz Postmana šaljemo `POST /narudzbe` s JSON tijelom `{"proizvod_id": 7, "kolicina": 2}`. _NaručivanjeServis_ dohvati od servisa _KatalogServis_ cijenu tipkovnice (40 eura) i zabilježi narudžbu 42 za dva komada. Zatim pošalje servisu _PlaćanjeServis_ `POST /placanja` s brojem narudžbe i iznosom od 80 eura. _PlaćanjeServis_ vrati identifikator plaćanja 91, koji _NaručivanjeServis_ uključi u odgovor Postmanu. Pomoću tog identifikatora klijent može provjeriti je li plaćanje dovršeno.

**Koje bismo još pozive mogli uvesti?** U tablici su primjeri za prošireni webshop, uz dva poziva servisa _NaručivanjeServis_ koja već koristimo pri kupnji.

| Tko šalje zahtjev?  | Tko zaprima zahtjev? | Svrha poziva                                             | Primjena            |
| ------------------- | -------------------- | -------------------------------------------------------- | ------------------- |
| _NaručivanjeServis_ | _KatalogServis_      | Dohvaća cijenu odabranog proizvoda.                      | U primjeru          |
| _NaručivanjeServis_ | _PlaćanjeServis_     | Traži naplatu narudžbe.                                  | U primjeru          |
| _KatalogServis_     | _NaručivanjeServis_  | Traži popis najprodavanijih proizvoda.                   | _Moguće proširenje_ |
| _KatalogServis_     | _PlaćanjeServis_     | Dohvaća dostupne načine plaćanja za prikaz kupcu.        | _Moguće proširenje_ |
| _PlaćanjeServis_    | _KatalogServis_      | Dohvaća naziv proizvoda za opis transakcije.             | _Moguće proširenje_ |
| _PlaćanjeServis_    | _NaručivanjeServis_  | Obavještava _NaručivanjeServis_ da je plaćanje dovršeno. | _Moguće proširenje_ |

<div class="page-break"></div>

# 4. Vlasništvo nad podacima u mikroservisima

U webshopu iz prethodnog poglavlja _KatalogServis_ zna koliko tipkovnica trenutačno košta, _NaručivanjeServis_ zna po kojoj ju je cijeni kupac naručio, a _Plaćanje_ zna je li naplata prošla.

Drugim riječima, **svaki je servis odgovoran za zapise iz svojeg dijela sustava** i jedini izravno čita i mijenja svoju bazu. Takvu organizaciju/paradigmu zovemo **baza po servisu** (engl. _database per service_).

<img src="screenshots/baza-po-servisu.png" width="95%">

> Slika 12. Servis za narudžbe i servis za kupce zasebno upravljaju svojim tablicama. [Chris Richardson, Database per Service](https://microservices.io/patterns/data/database-per-service.html)

## 4.1 Tri servisa, tri lokalne baze

Za vježbu koristit ćemo lokalni **SQLite**, po jednu datoteku za svaki servis. Pythonov modul [`sqlite3`](https://docs.python.org/3/library/sqlite3.html) otvara bazu izravno iz datoteke pa za vježbu ne trebamo pokretati dodatni poslužiteljski proces.

Brojevi narudžbe i plaćanja u tablici služe kao primjer. U pokrenutom webshopu identifikatore dodjeljuje SQLite.

<p align="center">
  <img src="screenshots/webshop-sqlite.svg" alt="Strelica POST /narudzbe vodi od HTTP klijenta do web poslužitelja servisa NaručivanjeServis na portu 8081. Njegova klijentska sesija šalje GET /proizvodi/7 servisu katalog_servis.py na portu 8080 i POST /placanja servisu placanje_servis.py na portu 8082. Svaki servis pristupa **vlastitoj SQLite bazi**. Baze su katalog.db, narudzbe.db i placanja.db." width="95%">
</p>

> Slika 13. Tijek kupnje u webshopu. _NaručivanjeServis_ HTTP-om poziva _KatalogServis_ i _PlaćanjeServis_, a svaki servis pristupa svojoj SQLite bazi. U ovoj i sljedećim ilustracijama isprekidani pravokutnik s ikonom cilindra označava SQLite bazu. Pune strelice pokazuju smjer HTTP zahtjeva. Isprekidane veze vode od svakog servisa do njegove lokalne datoteke baze.

Uvećani prikaz pokazuje kako je _KatalogServis_ organiziran u mapi `katalog_servis/`. Python datoteka sadrži web poslužitelj koji prima zahtjev i čita iz susjedne datoteke `katalog.db`. Klijentska sesija služi za izlazne HTTP pozive i na slici je označena kao opcionalna jer _KatalogServis_ u ovoj vježbi samo odgovara na zahtjeve.

<p align="center">
  <img src="screenshots/katalog-servis.svg" alt="Mapa katalog_servis sadrži katalog_servis.py i katalog.db. Python datoteka obuhvaća web poslužitelj na portu 8080 i opcionalnu klijentsku sesiju. Poslužitelj prima GET /proizvodi/7 i pristupa SQLite bazi lokalnim SQL upitom." width="95%">
</p>

> Slika 14. Struktura servisa _KatalogServis_ s datotekom `katalog_servis.py`, web poslužiteljem, opcionalnom klijentskom sesijom i bazom `katalog.db`.

Na zajedničkom prikazu klijentska sesija servisa _NaručivanjeServis_ šalje zahtjeve web poslužiteljima servisa _KatalogServis_ i servisa _PlaćanjeServis_. Svaki poslužitelj pristupa svojoj SQLite bazi lokalnim SQL upitom.

<p align="center">
  <img src="screenshots/webshop-tri-servisa-sqlite.svg" alt="Tri servisa imaju vlastite Python datoteke i SQLite baze. Iz klijentske sesije servisa NaručivanjeServis idu GET /proizvodi/7 prema servisu KatalogServis i POST /placanja prema servisu PlaćanjeServis. Isprekidane strelice označavaju lokalne SQL upite." width="95%">
</p>

> Slika 15. Pune strelice označavaju HTTP zahtjeve koje _NaručivanjeServis_ šalje drugim servisima. Isprekidane strelice označavaju lokalne SQL upite koje svaki servis šalje svojoj bazi podataka.

1. _NaručivanjeServis_ pozove `GET /proizvodi/7` na servisu _KatalogServis_. Iz odgovora preuzme cijenu od 40 € i u svoju bazu spremi količinu, jediničnu cijenu i ukupan iznos.
2. _NaručivanjeServis_ pozove `POST /placanja` s brojem narudžbe i iznosom. _PlaćanjeServis_ zapiše naplatu u svoju bazu i vrati njezin identifikator. _NaručivanjeServis_ taj identifikator doda svojem zapisu.
3. Identifikatori proizvoda i plaćanja u narudžbi služe kao reference pri HTTP pozivima. Svaka baza provjerava pravila za vlastite zapise.

### 4.1.1 SQLite – instalacija i izrada baze

<table role="presentation"><tr>
  <td width="145" align="center" style="border: 0"><img src="screenshots/sqlite-logo.png" alt="SQLite" width="125"></td>
  <td style="border: 0"><strong>SQLite</strong> je ugrađena baza podataka. Pythonov modul <a href="https://docs.python.org/3/library/sqlite3.html"><code>sqlite3</code></a> dio je standardne biblioteke.</td>
</tr></table>

Provjerite može li ga vaš Python učitati.

```bash
→ python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
```

Za ručni pregled baze iz terminala možete koristiti zaseban alat `sqlite3`. Provjerite je li dostupan.

```bash
→ sqlite3 --version
```

Ako nedostaje, na macOS-u s Homebrewom pokrenite `brew install sqlite`, a na Ubuntu ili Debianu `sudo apt install sqlite3`. Ako koristite druge _package manager_ alate, instalirejte pomoću njih.

Na Windowsu preuzmite arhivu `sqlite-tools` (`Command-line tools for Windows x64`) za svoju arhitekturu sa [službene stranice SQLitea](https://www.sqlite.org/download.html), raspakirajte je i iz te mape u PowerShellu pokrenite `.\sqlite3.exe --version`. Za naredbe u nastavku u tom slučaju umjesto `sqlite3` upišite put do raspakiranog programa.

**Sintaksa:**

```bash
→ sqlite3 naziv_baze.db
```

U mapi [`katalog_servis`](examples/4.0/katalog_servis) otvorite bazu servisa `katalog.db`. Ako datoteka još ne postoji, SQLite će je stvoriti pri prvom upisu.

```bash
→ sqlite3 katalog.db
```

U interaktivnom promptu `sqlite>` izradite tablicu i unesite proizvod. `PRIMARY KEY` jednoznačno identificira redak, a SQL naredbu završavamo točkom sa zarezom.

**Sintaksa:**

```sql
CREATE TABLE IF NOT EXISTS naziv_tablice (
    stupac TIP OGRANIČENJA
);

INSERT INTO naziv_tablice (stupac) VALUES (vrijednost);

SELECT stupac FROM naziv_tablice WHERE uvjet;
```

_Primjer izrade tablice te unosa i dohvata tipkovnice:_

```sql
-- examples/4.0/katalog_servis/izradi_katalog_bazu.sql
CREATE TABLE IF NOT EXISTS proizvodi (
    id INTEGER PRIMARY KEY,
    naziv TEXT NOT NULL,
    cijena_eur INTEGER NOT NULL CHECK (cijena_eur > 0)
);

INSERT OR IGNORE INTO proizvodi (id, naziv, cijena_eur) VALUES
    (7, 'Tipkovnica', 40),
    (8, 'Miš', 20),
    (9, 'Monitor', 180),
    (10, 'Laptop', 750);

SELECT naziv, cijena_eur FROM proizvodi WHERE id = 7;
```

Rezultat je `Tipkovnica|40`. Naredbom `.tables` provjerite popis tablica, a naredbom `.quit` izađite iz alata. [Dokumentacija SQLite CLI-ja](https://www.sqlite.org/cli.html)

U [`business.py` servisa Katalog](examples/4.0/katalog_servis/business.py) pogledajte kako funkcija `dohvati_proizvod()` čita proizvod iz iste baze. Znak `?` označava mjesto za identifikator proizvoda, a `fetchone()` vraća jedan redak ili `None` ako proizvod nije pronađen.

Za programsku izradu baza svih triju servisa otvorite mapu [`examples/4.0`](examples/4.0) i pokrenite sljedeću naredbu. Skripta `izradi_baze.py` za svaku bazu izvršava odgovarajuću SQL datoteku i ispisuje punu putanju do baze.

```bash
# Prebaciti se u mapu examples/4.0
→ python3 izradi_baze.py
```

Putanje u tablici navedene su u odnosu na mapu `examples/4.0`.

| Baza            | SQL datoteka                                  | Gdje se baza pohranjuje          |
| --------------- | --------------------------------------------- | -------------------------------- |
| Katalog servisa | `katalog_servis/izradi_katalog_bazu.sql`      | `katalog_servis/katalog.db`      |
| Narudžbe        | `narucivanje_servis/izradi_narudzbe_bazu.sql` | `narucivanje_servis/narudzbe.db` |
| Plaćanja        | `placanje_servis/izradi_placanja_bazu.sql`    | `placanje_servis/placanja.db`    |

Početni katalog sadrži tipkovnicu (40 €), miš (20 €), monitor (180 €) i laptop (750 €). Tablice narudžbi i plaćanja u ovoj vježbi počinju prazne. Svaki servis pri pokretanju izvršava istu SQL skriptu i otvara bazu u svojoj mapi. Ponovnim pokretanjem skripte za izradu zadržavate postojeće podatke.

#### DB Browser for SQLite

`sqlite` možete pregledavati iz terminala (primjeri iznad), ili možete preuzeti besplatni sqlite GUI [DB Browser for SQLite](https://sqlitebrowser.org/) koji omogućuje pregled i uređivanje baza u prozorskom sučelju.

Otvorite DB Browser i u izborniku `File` odaberite `Open Database`. U mapi [`examples/4.0/katalog_servis`](examples/4.0/katalog_servis) otvorite datoteku `katalog.db`. U kartici `Browse Data` možete pregledati tablicu proizvoda, a u kartici `Execute SQL` možete isprobati SQL upite.

<p align="center">
  <img src="screenshots/db-browser-katalog.png" alt="Kartica Browse Data prikazuje četiri proizvoda iz baze katalog.db i njihove cijene u eurima." width="85%">
</p>

> Slika 16. Pregled tablice `proizvodi` u alatu DB Browser for SQLite.

Provjerite jesu li uspješno izrađene i preostale SQL baze.

### 4.1.2 Sinkrona obrada zahtjeva

Webshop iz mape [`examples/4.0`](examples/4.0) koristi **sinkronu obradu zahtjeva**. Klijentov zahtjev `POST /narudzbe` ostaje otvoren dok _NaručivanjeServis_ prvo čeka odgovor Kataloga, a zatim odgovor Plaćanja.

**Pokretanje i demonstracija**

U [`narucivanje_servis.py`](examples/4.0/narucivanje_servis/narucivanje_servis.py) otvorite funkciju `kreiraj_narudzbu()`. Nakon spremanja narudžbe, `sesija.post()` šalje njezin identifikator i iznos servisu Plaćanje na rutu `/placanja`. Svaki servis u svojoj datoteci `business.py` radi s vlastitom bazom.

Otvorite mapu [`examples/4.0`](examples/4.0) u tri terminala. U svakom pokrenite po jedan servis:

```bash
# Terminal 1
→ python3 katalog_servis/katalog_servis.py

# Terminal 2
→ python3 placanje_servis/placanje_servis.py

# Terminal 3
→ python3 narucivanje_servis/narucivanje_servis.py
```

Za demonstraciju otvorite [FIPU-webshop](examples/4.0/react_client) u četvrtom terminalu. Iz mape `examples/4.0` pokrenite:

```bash
→ cd react_client
→ npm ci
→ npm run dev
```

**Pokretanje s Makefileom**

Aktivirajte Python okruženje s instaliranim `aiohttp`. Iz mape `examples/4.0` jednom pokrenite `npm --prefix react_client ci` za pripremu klijenta. Zatim naredbom `make all` u jednom terminalu pokrenite sva tri servisa i klijent. Ako je potreban port zauzet, naredba ispiše njegov broj i prekine pokretanje. Za gašenje pritisnite `Ctrl+C`.

Za pokretanje u zasebnim terminalima iz iste mape koristite `make katalog`, `make narucivanje`, `make placanje` i `make client`. Za izradu svih baza pokrenite `make databases`.

Otvorite adresu koju Vite ispiše u terminalu. Klijent dohvaća sve proizvode iz Kataloga pozivom `GET /proizvodi`. Odaberite proizvod i količinu i kliknite **Naruči**. Naručivanje sprema narudžbu, a klijent s dobivenim identifikatorom provjerava status u servisu Plaćanje. Na stranici **Mikroservisi** pratite putanje i HTTP statuse zahtjeva koje je poslao preglednik.

<p align="center">
  <img src="CleanShot 2026-12-10 at 13.08.08.png" alt="FIPU Webshop s katalogom proizvoda, plaćenom narudžbom i popisom HTTP poziva">
</p>

> Slika 17. FIPU Webshop prikazuje katalog proizvoda, potvrdu plaćene narudžbe te putanje i statuse HTTP poziva.

## 4.2 Koncepti: Slaba povezanost i samostalnost servisa

Slaba povezanost (engl. _loose coupling_) i samostalnost servisa (engl. _self-contained service_) dva su ključna koncepta u arhitekturi mikroservisa.

**Slaba povezanost** (engl. _loose coupling_) znači da servisi komuniciraju preko dogovorenog programskog sučelja (npr. REST API). Ugovor tog sučelja određuje koje zahtjeve servis prihvaća i kakve odgovore vraća. Dok servis poštuje ugovor, može mijenjati svoju unutarnju implementaciju bez izmjena u servisima koji ga pozivaju; **odnosno, svaki servis mora imati minimalno znanje o implementaciji i ovisnostima drugih servisa u arhitekturi**. Što to konkretno znači? Mikroservisi mogu biti napisani u različitim programskim jezicima, koristiti različite baze podataka i raditi na različitim operacijskim sustavima. **Ako se ugovor, odnosno API, ne promijeni, klijenti moraju moći nastaviti koristiti servis bez izmjena u vlastitom kodu.**

> _Primjer:_ U Webshopu _NaručivanjeServis_ šalje zahtjev `GET /proizvodi/7` servisu _KatalogServis_ i iz odgovora čita cijenu tipkovnice iz polja `cijena_eur`. _KatalogServis_ može preimenovati stupac u svojoj bazi ili prijeći sa SQLitea na PostgreSQL. Ako ruta i odgovor i dalje poštuju isti ugovor, _NaručivanjeServis_ **može istim kodom dohvatiti cijenu**.

<p align="center">
  <img src="screenshots/webshop-slaba-povezanost.svg" alt="Dohvat cijene tipkovnice izravnim SQL upitom (jaka povezanost) i pozivom javnog API-ja kataloga (slaba povezanost).">
</p>

> Slika 18. Dohvat cijene tipkovnice izravnim SQL upitom (jaka povezanost) i pozivom javnog API-ja kataloga (slaba povezanost).

---

**Samostalnost servisa** (engl. _self-contained service_) znači da servis može odgovoriti na **sinkroni** zahtjev klijenta **bez čekanja na odgovor drugog servisa**. Samostalnost možemo provjeriti za pojedinu operaciju. Kad bi drugi servis upravo sada bio nedostupan, bi li naš servis svejedno mogao vratiti očekivani odgovor?

_Primjer:_ U Webshopu **pregled postojeće narudžbe** jest samostalna operacija. Na zahtjev `GET /narudzbe/42` _NaručivanjeServis_ čita narudžbu iz vlastite baze. Ako je kupac naručio dvije tipkovnice po 40 €, servis može vratiti spremljeni iznos od 80 € čak i kad je _KatalogServis_ nedostupan.

Pri **izradi nove narudžbe** isti servis ima dvije sinkrone ovisnosti. Prije nego što kupcu vrati uspješan odgovor na `POST /narudzbe`, _NaručivanjeServis_ mora obaviti dva poziva.

1. Od servisa _KatalogServis_ traži cijenu proizvoda i čeka odgovor.
2. Zatim od servisa _PlaćanjeServis_ traži izradu plaćanja i čeka identifikator plaćanja.

> Ovisnosti su sinkrone jer _NaručivanjeServis_ **mora dobiti odgovor obaju servisa da bi kupcu mogao potvrditi izradu narudžbe**. Od _KatalogServisa_ treba cijenu kako bi znao iznos za koji traži izradu plaćanja. Od PlaćanjeServisa treba identifikator izrađenog plaćanja. Dok čeka bilo koji od tih odgovora, kupčev zahtjev `POST /narudzbe` ostaje otvoren/ostaje visiti.

Kako bismo i **zaprimanje narudžbe** učinili samostalnim? _NaručivanjeServis_ mogao bi čuvati lokalnu kopiju cijena koju ažurira kad primi obavijest o promjeni u katalogu. Tada bi mogao odmah izračunati iznos, spremiti narudžbu sa statusom „na čekanju” i kupcu vratiti njezin identifikator. Plaćanje bi pokrenuo porukom, a status ažurirao kada stigne ishod. Kupac bi tim prvim odgovorom dobio potvrdu primitka narudžbe. Konačni ishod provjerio bi naknadno.

Dakle, ideja je **odvojiti _read_ od _write_ modela**.

- **Kanal za poruke** (engl. _message channel_) služi za prijenos poruka između servisa. Pošiljatelj šalje poruku na kanal, a primatelj je preuzima i obrađuje. Primjerice, _NaručivanjeServis_ mogao bi na kanal za naplatu poslati **naredbu** „Naplati 80 € za narudžbu 42”. Time od servisa _PlaćanjeServis_ traži da izvrši određenu radnju. [Enterprise Integration Patterns, Message Channel](https://www.enterpriseintegrationpatterns.com/patterns/messaging/MessageChannel.html)

- **Kanal za događaje** (engl. _event channel_) vrsta je kanala za poruke kojim servis objavljuje što se već dogodilo. Nakon uspješne naplate _PlaćanjeServis_ mogao bi objaviti **događaj** „Plaćanje za narudžbu 42 potvrđeno je”. Svaki pretplaćeni servis može reagirati prema svojim potrebama. Primjerice, _NaručivanjeServis_ na temelju tog događaja ažurira status narudžbe. [Enterprise Integration Patterns, Event Message](https://www.enterpriseintegrationpatterns.com/patterns/messaging/EventMessage.html)

- [CQRS (engl. _Command Query Responsibility Segregation_)](https://microservices.io/patterns/data/cqrs.html) obrazac je u kojem se **model za promjenu podataka odvaja od modela za njihovo čitanje**. **Naredba** traži promjenu stanja, a **upit** dohvaća podatke. U asinkronoj inačici webshopa naredbu „Promijeni cijenu tipkovnice na 45 €” obradio bi _KatalogServis_. Nakon upisa objavio bi događaj o promjeni cijene. _NaručivanjeServis_ iz tog bi događaja ažurirao svoj **model za čitanje** – lokalnu tablicu s identifikatorima proizvoda i cijenama. Pri sljedećoj narudžbi mogao bi pročitati cijenu iz te tablice bez poziva katalogu. Dok događaj još nije obrađen, lokalni upit može vratiti prethodnu cijenu od 40 €.

---

#### Primjer – narudžba u aplikaciji za dostavu hrane

Klijent šalje `POST /orders` i očekuje odgovor, primjerice, unutar 600 ms. U izradi narudžbe sudjeluju četiri servisa. **(1) Servis restorana** vodi jelovnik i cijene, **(2) servis kupaca** provjerava status kupca, **(3)servis kuhinje** izrađuje nalog za pripremu jela, a **(4) računovodstveni servis** autorizira plaćanje karticom.

**1. Sinkrona obrada.** Klijent šalje `POST /orders` i čeka dok servis za narudžbe poziva ostale servise putem REST-a ili gRPC-a. Primjerice, dok računovodstveni servis provjerava može li autorizirati plaćanje, klijentov HTTP zahtjev ostaje otvoren. Kad svi potrebni koraci uspiju, klijent dobiva potvrdu narudžbe. Ako neki servis ne odgovori na vrijeme, zahtjev može završiti pogreškom.

<p align="center">
  <img src="screenshots/dostava-hrane-sinkrona-obrada.png" alt="Sinkrona izrada narudžbe u aplikaciji za dostavu hrane. Klijent čeka dok servis za narudžbe prikupi odgovore ostalih servisa.">
</p>

> Slika 19. Sinkrona izrada narudžbe u aplikaciji za dostavu hrane. Klijent čeka dok servis za narudžbe prikupi odgovore ostalih servisa.

**2. Asinkrona obrada.** Servis za narudžbe provjeri stavke i izračuna cijenu iz lokalne kopije jelovnika (CQRS). Spremi narudžbu u stanju `PENDING` i vrati klijentu njezin identifikator. Time je primitak potvrđen i HTTP zahtjev završen. Provjera kupca, priprema naloga za kuhinju i autorizacija plaćanja nastavljaju se razmjenom poruka. Klijent naknadno pozivom `GET /orders/{orderId}` provjerava je li narudžba još u obradi, odobrena ili odbijena.

**Saga obrazac** povezuje te korake u jedan poslovni postupak. Svaki servis svoju promjenu potvrđuje zasebnom transakcijom u vlastitoj bazi. Ako kasniji korak ne uspije zbog poslovnog pravila, **kompenzacijska transakcija** ([engl. Compensating transaction](https://en.wikipedia.org/wiki/Compensating_transaction)) poništava poslovni učinak ranijeg koraka.

- Primjerice, ako je kuhinja već otvorila nalog za pripremu jela, a plaćanje je potom odbijeno, kuhinja kompenzacijskom transakcijom otkazuje nalog. [Saga obrazac](https://microservices.io/patterns/data/saga.html)

<p align="center">
  <img src="screenshots/dostava-hrane-asinkrona-obrada.png" alt="Asinkrona izrada narudžbe u aplikaciji za dostavu hrane. Klijent dobiva potvrdu primitka, a servisi nastavljaju obradu razmjenom poruka.">
</p>

> Slika 20. Asinkrona izrada narudžbe u aplikaciji za dostavu hrane. Klijent dobiva potvrdu primitka, a servisi nastavljaju obradu razmjenom poruka.

Glavna je razlika u tome **što klijent zna kada primi odgovor na `POST /orders`**. Na slici 17 zna ishod obrade narudžbe. Na slici 18 zna da je narudžba zaprimljena, a ishod saznaje naknadno.

| Pitanje                          | Slika 19 – sinkrona obrada                                                                                                                                               | Slika 20 – asinkrona obrada                                                                                                                                                                                                                  |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Kada klijent dobiva odgovor?** | Nakon što servis za narudžbe prikupi odgovore ostalih servisa. Do tada klijent čeka.                                                                                     | Nakon što servis zabilježi narudžbu u stanju `PENDING` i pokrene obradu. Klijent dobiva ID narudžbe već dok se kupac još provjerava.                                                                                                         |
| **Kako servisi surađuju?**       | Servis za narudžbe pozove servis kupaca. Rezultat provjere dobije u odgovoru na taj poziv pa zatim pozove kuhinju. Kupčev izvorni zahtjev ostaje otvoren tijekom obrade. | Servis za narudžbe pošalje naredbu `validateConsumer` i kupcu vrati broj narudžbe. Rezultat provjere stigne naknadno kao zasebna poruka (`reply message`). Primitak te poruke pokreće sljedeći korak: slanje naredbe `createTicket` kuhinji. |
| **Kako klijent saznaje ishod?**  | Dobiva ga u odgovoru na izvorni `POST /orders`.                                                                                                                          | Naknadno poziva `GET /orders/{orderId}` kako bi provjerio je li narudžba još u obradi, odobrena ili odbijena.                                                                                                                                |

**Pratite isprekidanu strelicu `response` koja se vraća klijentu.** Na slici 17 nalazi se na dnu, nakon svih međuservisnih poziva. Na slici 18 klijent dobiva odgovor prije nego što servisu za narudžbe stigne prvi `reply message`. Tom porukom servis za narudžbe doznaje ishod provjere kupca i pokreće sljedeći korak.

U oba primjera provjera kupca prethodi otvaranju naloga u kuhinji. **Asinkrona obrada ovdje znači da se postupak može nastaviti nakon završetka klijentova HTTP zahtjeva**, čak i kad se pojedini koraci moraju izvršiti redom.

> **Pitanje?** Zašto je ovakav obrazac ponašanja poželjan i odgovara nam kod self-contained obrasca?
>
> Zato što na slici 18 **servis za narudžbe može samostalno odgovoriti na pitanje „Jesi li zaprimio moju narudžbu?”** Za taj odgovor ima sve što mu treba. Cijenu može pročitati iz lokalne kopije jelovnika, narudžbu spremiti u svoju bazu i kupcu vratiti njezin broj i status `PENDING`.
>
> Zamisli da je **servis za provjeru kupaca trenutačno ugašen**. Što se događa kad klikneš „Naruči”?
>
> - **Na slici 17** servis za narudžbe čeka provjeru kupca prije nego što ti odgovori. Ako provjera ne uspije na vrijeme, zahtjev završava pogreškom.
> - **Na slici 18** svejedno možeš dobiti odgovor „Narudžba 42 je zaprimljena”. Narudžba ostaje na čekanju, a obrada se može nastaviti kad servis za provjeru kupaca ponovno bude dostupan.

<p align="center">
  <img src="screenshots/usporedba-2pc-i-sage.png" alt="Usporedba dvofazne potvrde (2PC) i sage. Strelice u donjem dijelu prikazuju poruke koje povezuju lokalne transakcije.">
</p>

> Slika 21. Usporedba dvofazne potvrde (2PC) i sage. Strelice u donjem dijelu prikazuju poruke koje povezuju lokalne transakcije.

**3. Opći obrazac.** Slika 22 prikazuje samostalan servis (_Self-Contained Service_) i dvije vrste suradnje s drugim servisima. Strelice lijevo prikazuju HTTP zahtjev klijenta i odgovor servisa. Za obradu zahtjeva servis može izvršiti logiku u vlastitom modulu (_Embedded Module_) i pročitati lokalno dostupne podatke. Tako klijentu može odgovoriti bez čekanja na drugi servis.

**Saga participant Service** (gore desno) označava servis koji sudjeluje u sagi.

- Jedan korak sage je **radnja koju jedan servis obavi i potvrdi u svojoj bazi jednom lokalnom transakcijom**. Kanalom za poruke (_Message channel_) servis može primiti naredbu za tu radnju i javiti njezin ishod.

- Broj koraka ovisi o poslovnom postupku. Slika 22 prikazuje način komunikacije sa sudionikom, a ukupan broj koraka pojedine sage vidi se tek kad opišemo cijeli postupak.

**CQRS data owner Service** (dolje desno) označava servis odgovoran za izvorne podatke. Cilindar ispod njega prikazuje njegovu bazu. Kada promijeni podatak, servis može objaviti događaj o promjeni putem kanala za događaje (_Event channel_).

**CQRS Replica** (dolje lijevo) označava lokalnu kopiju podataka koje samostalan servis treba za čitanje. Samostalan servis **prima događaje o promjenama i prema njima ažurira svoju kopiju**. Dok događaj još nije obrađen, vrijednost u replici može se razlikovati od vrijednosti u izvornoj bazi.

_Primjer primjene u dostavi hrane._ Servis restorana mogao bi biti vlasnik cijena jela, a servis za narudžbe mogao bi održavati njihovu lokalnu kopiju. Kad restoran objavi promjenu cijene pizze s 10 € na 12 €, servis za narudžbe ažurira svoju kopiju na 12 €.

Pojednostavljena saga za potvrdu narudžbe mogla bi imati **tri koraka**:

1. **Servis za narudžbe** spremi novu narudžbu u stanju `PENDING`.
2. **Računovodstveni servis** rezervira sredstva za plaćanje i zabilježi rezervaciju.
3. **Servis za narudžbe** primi potvrdu o rezervaciji i promijeni stanje narudžbe u `ODOBRENA`.

U ovom primjeru dva servisa obavljaju tri koraka jer servis za narudžbe sudjeluje dvaput. Ako rezervacija sredstava bude odbijena, servis za narudžbe u završnom koraku označava narudžbu kao `ODBIJENA`.

<p align="center">
  <img src="screenshots/samostalan-servis.png" alt="Samostalan servis odgovara na zahtjev klijenta bez čekanja na odgovor drugog servisa.">
</p>

> Slika 22. Samostalan (engl. Self-Contained Service) servis odgovara na zahtjev klijenta bez čekanja na odgovor drugog servisa koristeći lokalno dostupne podatke. Ako je potrebno, može sudjelovati u sagi ili održavati lokalnu kopiju podataka iz drugog servisa.

#### Zapamtite sljedeće pojmove kod mikroservisa:

- **Slaba povezanost** znači da servisi komuniciraju preko dogovorenog sučelja (API-ja) i ne ovise o unutarnjoj implementaciji drugih servisa.
- **Samostalnost servisa** znači da servis može odgovoriti na zahtjev klijenta bez čekanja na odgovor drugog servisa. Ako je potrebno, može sudjelovati u sagi ili održavati lokalnu kopiju podataka iz drugog servisa.
- **Saga obrazac** omogućuje koordinaciju više lokalnih transakcija u različitim servisima. Ako neki korak ne uspije, kompenzacijska transakcija poništava učinak ranijeg koraka.
- **Database per service** znači da svaki servis ima vlastitu bazu podataka i izravno joj pristupa samo taj servis. Ostali servisi traže podatke preko njegovog API-ja.
- **CQRS obrazac** odvaja model za promjenu podataka od modela za njihovo čitanje. Naredba traži promjenu stanja, a upit dohvaća podatke. U asinkronoj inačici webshopa naredbu „Promijeni cijenu tipkovnice na 45 €” obradio bi _KatalogServis_. Nakon upisa objavio bi događaj o promjeni cijene. _NaručivanjeServis_ iz tog bi događaja ažurirao svoj **model za čitanje** – lokalnu tablicu s identifikatorima proizvoda i cijenama.
- **Kanal za poruke** (engl. _message channel_) služi za prijenos poruka između servisa. Pošiljatelj šalje poruku na kanal, a primatelj je preuzima i obrađuje. Primjerice, _NaručivanjeServis_ mogao bi na kanal za naplatu poslati **naredbu** „Naplati 80 € za narudžbu 42”. Time od servisa _PlaćanjeServis_ traži da izvrši određenu radnju.
- **Kanal za događaje** (engl. _event channel_) vrsta je kanala za poruke kojim servis objavljuje što se već dogodilo. Nakon uspješne naplate _PlaćanjeServis_ mogao bi objaviti **događaj** „Plaćanje za narudžbu 42 potvrđeno je”. Svaki pretplaćeni servis može reagirati prema svojim potrebama. Primjerice, _NaručivanjeServis_ na temelju tog događaja ažurira status narudžbe.

### 4.2.1 Asinkrona obrada zahtjeva u webshopu

U mapi [`examples/4.2`](examples/4.2) pokrećemo isti webshop s asinkronom obradom narudžbi. `POST /narudzbe` vraća **`202 Accepted`**, identifikator i stanje `PENDING`. Klijent naknadno prati ishod preko `GET /narudzbe/{id}`.

**CQRS replika.** _KatalogServis_ mijenja cijenu u tablici `proizvodi` i u istoj transakciji upisuje događaj u `dogadaji_cijena`. _NaručivanjeServis_ preuzima događaje po redu i ažurira tablicu [`cqrs_replica_cijena`](examples/4.2/narucivanje_servis/izradi_narudzbe_bazu.sql) u svojoj bazi. Iz replike čita cijene za prikaz i izračun iznosa. Nakon promjene cijene replika može kratko vraćati prethodnu vrijednost. Već spremljene narudžbe zadržavaju cijenu po kojoj su zaprimljene.

**Saga.** _NaručivanjeServis_ u jednoj transakciji sprema narudžbu i naredbu u `nalozi_za_placanje`. _PlaćanjeServis_ naknadno preuzima naredbu i sprema ishod u svoju bazu. _NaručivanjeServis_ preuzima ishod i zaključuje narudžbu kao `POTVRDENA` ili `ODBIJENA`. Kod odbijanja kompenzacijski korak zatvara zaprimljenu narudžbu i ostavlja zapis o ishodu.

Poruke se u ovom primjeru čuvaju u SQLite bazama servisa koji ih stvaraju, a drugi servisi ih periodički preuzimaju HTTP-om u pozadini. Kad se servis ponovno pokrene, nastavlja od posljednje obrađene poruke. Jedinstveni broj narudžbe u bazi Plaćanja sprječava dvostruku naplatu iste narudžbe.

**Pokretanje i demonstracija**

Otvorite mapu [`examples/4.2`](examples/4.2) u više terminala i aktivirajte Python okruženje s instaliranim `aiohttp`. Servisi pri pokretanju stvaraju svoje baze.

```bash
# Terminal 1
→ cd katalog_servis
→ python3 katalog_servis.py

# Terminal 2
→ cd narucivanje_servis
→ python3 narucivanje_servis.py

# Terminal 3 (pokrenite nakon prve probne narudžbe)
→ cd placanje_servis
→ python3 placanje_servis.py

# Terminal 4
→ cd react_client
→ npm ci
→ npm run dev
```

**Pokretanje s Makefileom**

Ostanite u mapi `examples/4.2` u svakom terminalu. Nakon što jednom pokrenete `npm --prefix react_client ci`, za demonstraciju pokrenite `make katalog`, `make narucivanje` i `make client` u zasebnim terminalima. Nakon prve narudžbe pokrenite `make placanje` u četvrtom terminalu da biste vidjeli kako se narudžba obradi kad Plaćanje postane dostupno.

Za istodobno pokretanje svih servisa i klijenta koristite `make all`. Za izradu svih baza pokrenite `make databases`.

1. Otvorite adresu koju Vite ispiše. Ako se replika još učitava, kliknite **Osvježi cijene iz CQRS replike**. Naručite tipkovnicu dok Plaćanje još nije pokrenuto. U prikazu **Mikroservisi monitoring** provjerite da je `POST /narudzbe` vratio `202` i da narudžba ostaje na čekanju.
2. Pokrenite Plaćanje. Webshop će pri sljedećim provjerama prikazati da je narudžba potvrđena. Zatim naručite dva laptopa. Simulacija odbija iznose iznad 1.000 €, pa ćete vidjeti i stanje `ODBIJENA`.
3. Promijenite cijenu tipkovnice na 45 € u Katalogu. Pričekajte da Naručivanje preuzme događaj i osvježite cijene. Nova narudžba koristi 45 €, a prethodna zadržava 40 €. Nakon što se promjena pojavi u replici, ugasite Katalog i pokušajte ponovno naručiti.

```bash
→ curl -X PATCH http://127.0.0.1:8180/proizvodi/7/cijena \
  -H 'Content-Type: application/json' \
  -d '{"cijena_eur":45}'
```

> Zapamtite: Asinkrona obrada je uvijek poželjna kod mikroservisne arhitekture kako bismo izbjegli čekanje na odgovor drugog servisa te na taj način zadovoljili i principe **samostalnosti servisa** i **slabe povezanosti**.

## 4.3 Zadatak – nacrtajte proizvoljnu mikroservisnu arhitekturu

**Zadatak donosi 2 boda.** Odaberite jednu od predloženih tema ispod ili osmislite vlastitu. U alatu [Excalidraw](https://excalidraw.com/) (ili drugom alatu po želji) nacrtajte mikroservisnu arhitekturu za odabranu temu.

Na crtežu prikažite **jednu konkretnu radnju korisnika** tako da se može pratiti put od njegova zahtjeva do odgovora.

- **Klijent i servisi.** Nacrtajte jednog vanjskog klijenta (npr. mobilnu aplikaciju) i barem tri mikroservisa. Svaki servis imenujte i uz njega kratko napišite za koji je dio posla odgovoran.
- **HTTP komunikacija i slaba povezanost** (_loosely coupled_). Strelicama prikažite poziv klijenta prema servisu i barem jedan poziv između servisa. Uz svaku strelicu napišite HTTP metodu i rutu, a uz nju što pozivatelj dobiva u odgovoru. Primjerice, `GET /knjige/7` vraća naslov i autora knjige. Servisi se oslanjaju na taj dogovoreni API.
- **Baza po servisu** (_database per service_). Unutar granice svakog servisa nacrtajte njegovu bazu i navedite koje zapise čuva. Izravan pristup toj bazi ima samo njezin servis. Ostali servisi traže podatke preko njegova API-ja.
- **Samostalnost servisa** (_self-contained service_). Na crtežu označite jednu operaciju na koju servis može odgovoriti i kad je susjedni servis nedostupan. Uz odgovor napišite koje podatke ima lokalno. Primjerice, servis za posudbe može vratiti rok povrata postojeće posudbe dok je katalog knjiga nedostupan jer rok čuva uz zapis posudbe.

Primjeri tema:

- **Gradska knjižnica.** Čitatelj u aplikaciji pronalazi knjigu, posuđuje primjerak i provjerava rok povrata.
- **Kino.** Posjetitelj odabire projekciju, rezervira sjedalo i kupuje ulaznicu.
- **Dostava hrane.** Kupac pregledava jelovnik, naručuje obrok i prati dostavu.
- **Studentska praksa.** Student pronalazi slobodno mjesto kod poslodavca, šalje prijavu i provjerava odluku mentora.
- **Glazbeni festival.** Posjetitelj pregledava raspored nastupa, kupuje festivalsku ulaznicu i prijavljuje se na radionicu.
- **Najam bicikala.** Korisnik pronalazi bicikl na postaji, pokreće najam i nakon povrata pregledava račun.
- **Veterinarska ambulanta.** Vlasnik odabire ljubimca, rezervira pregled i poslije čita nalaz veterinara.
- **Autobusni prijevoz.** Putnik pronalazi polazak, kupuje kartu i prati promjene perona.
- **Sportski turnir.** Kapetan prijavljuje ekipu, provjerava raspored utakmica i prati rezultate.
- **Muzej.** Posjetitelj pregledava izložbe, rezervira mjesto na vođenom obilasku i preuzima ulaznicu.
- **Servis računala.** Korisnik prijavljuje kvar, prihvaća ponudu za popravak i prati status radnog naloga.
- **Paketomat.** Primatelj odabire mjesto dostave, prati pošiljku i kodom otvara pretinac.

Predajete PNG sliku arhitekture.

<div class="page-break"></div>

# 5. Različiti protokoli u mikroservisnoj arhitekturi

## 5.1 HTTP(S)

<table role="presentation"><tr>
  <td width="145" align="center" style="border: 0"><img src="screenshots/http.svg" alt="HTTP" width="100"></td>
  <td style="border: 0">HTTP radi po modelu <strong>zahtjev–odgovor</strong>. Primjerice, klijent šalje <code>GET /narudzbe/42</code>, a servis vraća status <code>200 OK</code> i narudžbu u JSON formatu. HTTPS je HTTP preko TLS-a, koji štiti podatke u prijenosu.</td>
</tr></table>

## 5.2 WebSockets

<table role="presentation"><tr>
  <td width="145" align="center" style="border: 0"><img src="screenshots/ws.png" alt="WebSocket" width="80"></td>
  <td style="border: 0">WebSocket je nastao iz potrebe da preglednik i poslužitelj mogu slati poruke čim se pojave novi podaci. Obje strane pritom koriste istu otvorenu vezu. IETF je u prosincu 2011. objavio specifikaciju protokola RFC 6455. <a href="https://en.wikipedia.org/wiki/WebSocket#History">Povijest WebSocketa</a></td>
</tr></table>

Kupac želi pratiti status narudžbe. Mogao bi svakih nekoliko sekundi slati novi GET zahtjev, čak i dok se status ne mijenja. Uz **WebSocket** klijent jednom otvori vezu, a servis mu po istoj vezi šalje poruku čim narudžba prijeđe iz stanja `zaprimljena` u `spremna`. Veza je **dvosmjerna** pa i klijent može poslati poruku u bilo kojem trenutku.

U sljedećem primjeru klijent šalje HTTP zahtjev za prijelaz na WebSocket. Poziv `await ws.prepare(request)` na poslužitelju dovršava taj prijelaz. Od tog trenutka obje strane mogu razmjenjivati tekstualne ili binarne poruke dok jedna od njih ne zatvori vezu. Adresa počinje s `ws://`, odnosno `wss://` kada je veza zaštićena TLS-om.

<p align="center">
  <img src="screenshots/websocket-uspostava-razmjena-i-zatvaranje.png" alt="Klijent pokreće rukovanje, poslužitelj potvrđuje vezu, a zatim slijede dvosmjerna razmjena poruka i zatvaranje veze." width="65%">
</p>

> Slika 23. Plava strelica prikazuje HTTP zahtjev kojim klijent traži prijelaz na WebSocket, a zelena odgovor kojim poslužitelj prihvaća prijelaz. Žuta strelica ima dva vrha jer nakon uspostave veze obje strane mogu samostalno slati poruke. Crvena označava zatvaranje veze, koje može pokrenuti bilo koja strana.

### 5.2.1 WebSocket poslužitelj

Ovaj primjer definira WebSocket poslužitelj koji sluša na ruti `/ws`.

Kada klijent uspostavi vezu, poslužitelj prima poruke i odgovara s potvrdom primanja.

```python
# examples/5.2.1/websocket_posluzitelj.py
from aiohttp import web

async def websocket_handler(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)

    async for msg in ws:
        if msg.type == web.WSMsgType.TEXT:
            await ws.send_str(f"Primljena poruka: {msg.data}")
        elif msg.type == web.WSMsgType.ERROR:
            print(f'Veza zatvorena s greškom {ws.exception()}')

    print('WebSocket veza zatvorena')
    return ws

app = web.Application()
app.router.add_get('/ws', websocket_handler)
web.run_app(app, host='localhost', port=8080)
```

**Kako pokrenuti?**

U prvom terminalu otvorite mapu [`examples/5.2.1`](examples/5.2.1) i pokrenite poslužitelj. Ostavite ga pokrenutog za sljedeći primjer.

```bash
# Terminal 1
→ python3 websocket_posluzitelj.py
```

> Što ako su vam portovi već zauzeti i ne znate gdje su pokrenuti drugi procesi?
> Naredbom `lsof -i :8080` možete provjeriti koji proces koristi port 8080. Ako je to Python, možete ga zaustaviti naredbom `kill -9 <PID>`. Flag `-9` šalje signal `SIGKILL`, koji odmah prekida proces.

### 5.2.2 WebSocket klijent

```python
# examples/5.2.2/websocket_klijent.py
import aiohttp
import asyncio

async def websocket_client():
    async with aiohttp.ClientSession() as session:
        async with session.ws_connect('ws://localhost:8080/ws') as ws:
            await ws.send_str("Pozdrav, WebSocket poslužitelju!")
            msg = await ws.receive()

            if msg.type == aiohttp.WSMsgType.TEXT:
                print(f"Primljena poruka od poslužitelja: {msg.data}")
            elif msg.type == aiohttp.WSMsgType.ERROR:
                print(f'Veza zatvorena s greškom {ws.exception()}')

asyncio.run(websocket_client())
```

**Kako pokrenuti?**

Dok poslužitelj iz 5.2.1 radi u prvom terminalu, u drugom otvorite mapu [`examples/5.2.2`](examples/5.2.2) i pokrenite klijent.

```bash
# Terminal 2
→ python3 websocket_klijent.py
```

_Primjer u jednom procesu:_ Skripta pomoću `AppRunnera` pokrene poslužitelj, zatim otvori klijentsku sesiju i na kraju ugasi poslužitelj.

```python
# examples/5.2.2/websocket_jedan_proces.py
import asyncio
from aiohttp import web, ClientSession

# Definicija WebSocket poslužitelja
async def websocket_handler(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)

    async for msg in ws:
        if msg.type == web.WSMsgType.TEXT:
            await ws.send_str(f"Primljena poruka: {msg.data}")
        elif msg.type == web.WSMsgType.ERROR:
            print(f"Greška na vezi: {ws.exception()}")

    print("WebSocket veza zatvorena")
    return ws

# Pokretanje WebSocket poslužitelja koristeći AppRunner kako bismo mogli paralelno pokrenuti klijentsku sesiju
async def start_server():
    app = web.Application()
    app.router.add_get("/ws", websocket_handler)

    runner = web.AppRunner(app)
    await runner.setup()

    site = web.TCPSite(runner, "localhost", 8080)
    await site.start()

    print("Poslužitelj pokrenut na http://localhost:8080")
    return runner

# Definicija WebSocket klijenta
async def run_client():
    async with ClientSession() as session:
        async with session.ws_connect("ws://localhost:8080/ws") as ws:
            await ws.send_str("Pozdrav, WebSocket poslužitelju!")
            msg = await ws.receive()

            if msg.type == web.WSMsgType.TEXT:
                print(f"Klijent: {msg.data}")
            else:
                print(f"Neočekivana poruka: {msg}")



async def main():
    runner = await start_server()

    try:
        await run_client()
    finally:
        await runner.cleanup()

asyncio.run(main())
```

**Kako pokrenuti?**

U prvom terminalu zaustavite poslužitelj s `Ctrl+C`. U drugom terminalu, u istoj mapi, pokrenite primjer u jednom procesu.

```bash
# Terminal 2
→ python3 websocket_jedan_proces.py
```

Rezultat:

```text
Poslužitelj pokrenut na http://localhost:8080
Klijent: Primljena poruka: Pozdrav, WebSocket poslužitelju!
WebSocket veza zatvorena
```

## 5.3 API gateway

Kako preglednik zna kojem servisu poslati zahtjev? **API gateway** (pristupnik) daje mu jednu adresu za pristup aplikaciji.

**Pristupnik prema pravilima usmjeravanja odabire servis**, **prosljeđuje mu zahtjev i vraća njegov odgovor klijentu**. Tako preglednik može koristiti `/proizvodi` i `/narudzbe` na istoj adresi, iako ih obrađuju različiti servisi. Pristupnik može i provjeravati ovlasti, ograničiti broj zahtjeva ili objediniti odgovore više servisa.

U [odjeljku 1.2](#12-mikroservisna-arhitektura) naveli smo NGINX, Kong, Zuul i Traefik te upravljane usluge AWS API Gateway, Google Cloud Apigee i Azure API Management.

<table role="presentation"><tr>
  <td width="145" align="center" style="border: 0"><img src="screenshots/nginx-logo.svg" alt="NGINX" width="125"></td>
  <td style="border: 0">U FIPU Webshopu koristimo <strong>NGINX</strong> kao pristupnik na adresi <code>http://127.0.0.1:8000</code>. On poslužuje React aplikaciju te prosljeđuje HTTP zahtjeve i WebSocket vezu prema servisima.</td>
</tr></table>

<p align="center">
  <img src="screenshots/webshop-nginx.svg" alt="React klijent pristupa NGINX-u na portu 8000. Gateway usmjerava promet prema servisima KatalogServis, NaručivanjeServis i PlaćanjeServis. NaručivanjeServis izravno poziva KatalogServis preko HTTP-a i PlaćanjeServis preko gRPC-a." width="82%">
</p>

> Slika 24. NGINX usmjerava vanjski promet na tri servisa. _NaručivanjeServis_ izravno poziva _PlaćanjeServis_ preko gRPC-a na portu 50051.

Pravila usmjeravanja zapisujemo u datoteci [`nginx.conf`](examples/5.3/nginx.conf). Jednostavne **direktive** završavamo točkom sa zarezom (`;`), a povezane direktive grupiramo u **blokove** omeđene vitičastim zagradama (`{ }`).

**Sintaksa:&#x20;**

```nginx
http {
    server {
        listen adresa:port;

        location /putanja {
            proxy_pass http://adresa_servisa:port_servisa;
        }
    }
}
```

- U bloku `http` definiramo jedan ili više HTTP poslužitelja. Svaki opisujemo zasebnim blokom `server`.
- Direktiva `listen` određuje na kojoj adresi i portu NGINX prima zahtjeve klijenata.
- Blok `location /putanja` primjenjuje se na zahtjeve čija putanja počinje s `/putanja`. Ako odgovara više ovakvih prefiksa, NGINX odabire najdulji.
- Direktiva `proxy_pass` određuje kojem servisu NGINX prosljeđuje zahtjev. Ako iza porta izostavimo putanju, servis prima izvornu putanju zahtjeva.

_Primjer usmjeravanja zahtjeva za dohvat proizvoda i izradu narudžbe u FIPU Webshopu:_

```nginx
server {
    listen 127.0.0.1:8000;

    location /proizvodi {
        proxy_pass http://127.0.0.1:8280;
    }

    location /narudzbe {
        proxy_pass http://127.0.0.1:8281;
    }
}
```

Što se događa kad preglednik pošalje zahtjev na port `8000`?

- `GET /proizvodi` → NGINX prosljeđuje zahtjev servisu _KatalogServis_ na adresi `http://127.0.0.1:8280/proizvodi`.
- `POST /narudzbe` → NGINX prosljeđuje zahtjev servisu _NaručivanjeServis_ na adresi `http://127.0.0.1:8281/narudzbe`.

U oba slučaja NGINX vraća odgovor servisa pregledniku preko iste ulazne adrese.

## 5.4 FIPU Webshop – WebSocket, gRPC i API gateway

Kako kupac sazna da je naplata prošla? U [webshopu iz 4.2](examples/4.2) preglednik periodički provjerava narudžbu. U [ovom primjeru](examples/5.3) kupac dobiva ishod preko otvorene WebSocket veze. Zadržavamo tri servisa, njihove SQLite baze, CQRS repliku za prikaz kataloga i trajni nalog za naplatu. _NaručivanjeServis_ taj nalog šalje servisu _PlaćanjeServis_ gRPC pozivom.

### 5.4.1 gRPC ugovor

<table role="presentation"><tr>
  <td width="145" align="center" style="border: 0"><img src="screenshots/grpc.svg" alt="gRPC" width="125"></td>
  <td style="border: 0">Google je razvio gRPC na temelju iskustva sa svojim internim sustavom Stubby. Godine 2015. objavio je gRPC kao projekt otvorenog kôda. Pomoću njega jedan servis može pozvati metodu drugog servisa čak i kada su napisani u različitim programskim jezicima. <a href="https://en.wikipedia.org/wiki/GRPC#History">Povijest gRPC-a</a></td>
</tr></table>

- **Udaljeni poziv procedure** (engl. _remote procedure call_, RPC) poziv je metode na drugom servisu preko mreže. U našem webshopu _NaručivanjeServis_ tako poziva metodu `KreirajPlacanje` na servisu _PlaćanjeServis_.
- **gRPC ugovor** zapisujemo u datoteci `.proto`. U njoj navodimo koje metode servis nudi te koji tip poruke svaka metoda prima i vraća.
- **Protocol Buffers** (skraćeno _Protobuf_) služi za opis poruka i njihovo kodiranje u binarni oblik za prijenos. Primjerice, zahtjev za plaćanje sadrži broj narudžbe i iznos.
- **Stub** je objekt na strani klijenta preko kojeg pozivamo udaljene metode. Klasa `PlacanjeStub` generira se iz ugovora. Kad _NaručivanjeServis_ pozove `stub.KreirajPlacanje(...)`, gRPC pošalje zahtjev servisu _PlaćanjeServis_ i vrati njegov odgovor.

<p align="center">
  <img src="screenshots/grpc-stubovi-i-razmjena-protobuf-poruka.png" alt="Klijenti u Rubyju i Javi preko svojih gRPC stubova šalju zahtjeve servisu u C++-u i primaju odgovore." width="80%">
</p>

> Slika 25. Oba klijenta preko svojih stubova pozivaju gRPC servis u C++-u. Ruby klijent šalje jedan zahtjev i prima jedan odgovor, a Android klijent u Javi šalje jedan zahtjev i prima tok poruka.

U ugovoru [`protokoli/placanje.proto`](examples/5.3/protokoli/placanje.proto) metoda `KreirajPlacanje` prima jedan zahtjev i vraća jedan odgovor (engl. _unary RPC_).

```proto
service Placanje {
  rpc KreirajPlacanje (ZahtjevZaPlacanje) returns (PotvrdaPlacanja);
}
```

_NaručivanjeServis_ šalje `narudzba_id` i `iznos_eur`. _PlaćanjeServis_ vraća `placanje_id`, iznos i trenutačni status. Status `na_cekanju` znači da je _PlaćanjeServis_ spremio nalog. Kupac će ishod naplate primiti kasnije.

U pozadinskom zadatku servisa [_NaručivanjeServis_](examples/5.3/narucivanje_servis/narucivanje_servis.py) od spremljenog naloga izradimo `ZahtjevZaPlacanje` i pozovemo metodu preko objekta `stub`. Parametar `timeout` ograničava čekanje odgovora na tri sekunde.

```python
zahtjev = placanje_pb2.ZahtjevZaPlacanje(**nalog)
potvrda = await stub.KreirajPlacanje(zahtjev, timeout=3)
```

### 5.4.2 Tijek jedne kupnje

<p align="center">
  <img src="screenshots/webshop-grpc.svg" alt="Preglednik šalje narudžbu i prati status plaćanja preko NGINX API gatewaya. Terminal preko istog gatewaya potvrđuje naplatu. NaručivanjeServis izravno čita cijenu iz servisa KatalogServis preko HTTP-a i otvara plaćanje gRPC pozivom KreirajPlacanje." width="95%">
</p>

> Slika 26. Preglednik šalje narudžbu i prati status plaćanja preko API gatewaya (NGINX), a terminal ga koristi za potvrdu naplate. _NaručivanjeServis_ izravno poziva _KatalogServis_ preko HTTP-a i _PlaćanjeServis_ preko gRPC-a.

1. **HTTP narudžba.** Kupac odabere dvije tipkovnice i klikne **Naruči**. NGINX proslijedi `POST /narudzbe` servisu _NaručivanjeServis_. Za izvršenje kupnje servis pozove `GET /proizvodi/7` na _KatalogServisu_ i pohrani aktualnu jediničnu cijenu. Pri početnoj cijeni od 40 € narudžba iznosi **80 €**. I narudžbu i nalog sprema u istoj transakciji, a pregledniku vraća `202 Accepted` i broj narudžbe.
2. **gRPC nalog za plaćanje.** Pozadinski zadatak servisa [_NaručivanjeServis_](examples/5.3/narucivanje_servis/narucivanje_servis.py) šalje spremljeni nalog metodom `KreirajPlacanje`. Ako je _PlaćanjeServis_ ugašen, nalog ostaje u bazi za ponovni pokušaj. Jedinstveni `narudzba_id` u bazi servisa _PlaćanjeServis_ osigurava da ponovljeni poziv vrati isto plaćanje.
3. **WebSocket pretplata.** React provjerava `GET /narudzbe/{id}` dok _NaručivanjeServis_ ne vrati `placanje_id`. Tada otvara `/ws/placanja/{id}` preko gatewaya. [_PlaćanjeServis_](examples/5.3/placanje_servis/placanje_servis.py) odmah šalje stanje iz svoje baze, pa i klijent koji se ponovno spoji dobije aktualan podatak.
4. **Ishod naplate.** Klik na **Simuliraj WS** šalje `POST /placanja/{id}/potvrdi`. Do iznosa od 1.000 € _PlaćanjeServis_ sprema `placeno`, a iznad tog iznosa `odbijeno`. Servis upisuje ishod i šalje ga svim preglednicima koji prate to plaćanje. React mijenja prikaz čim primi WebSocket poruku. Kao u 4.2, _NaručivanjeServis_ u pozadini preuzima spremljene ishode te zaključuje svoju narudžbu kao `POTVRDENA` ili `ODBIJENA`.
5. **Simulacija dostave.** Nakon uspješne naplate _PlaćanjeServis_ kroz istu vezu šalje četiri JSON poruke s korakom i opisom dostave, jednu svakih pet sekundi. Svaka poruka dodaje redak sa zelenom kvačicom u Reactu. Nakon poruke o dostavi servis zatvara vezu kodom `1000`. Kod odbijene naplate zatvara je odmah nakon slanja ishoda. Ako se klijent ponovno spoji na uspješno plaćanje, servis ponovno prikazuje slijed simulirane dostave.

Za WebSocket rutu u [konfiguraciji NGINX-a](examples/5.3/nginx.conf) gateway prosljeđuje i zaglavlja za prijelaz s HTTP-a na otvorenu vezu.

```nginx
location /ws/placanja/ {
    proxy_pass http://127.0.0.1:8282;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
}
```

### 5.4.3 Pokretanje i demonstracija

**Kako pokrenuti?**

U svakom terminalu otvorite mapu [`examples/5.3`](examples/5.3). Za servise koristite isto Python okruženje. Za korisničko sučelje trebaju vam Node.js s npm-om i NGINX. NGINX na macOS-u možete instalirati naredbom `brew install nginx`, a na Debianu ili Ubuntuu naredbom `sudo apt install nginx`.

Jednom pripremite ovisnosti, iz ugovora generirajte Python module za gRPC klijenta i poslužitelja te izgradite React aplikaciju.

```bash
→ python3 -m pip install aiohttp grpcio-tools
→ python3 -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. protokoli/placanje.proto
→ npm --prefix react_client ci
→ npm --prefix react_client run build
```

U zasebnim terminalima pokrenite sljedeće naredbe. Svaki servis pri prvom pokretanju stvara svoju bazu u vlastitoj mapi.

| Terminal                | Naredba iz mape `examples/5.3`                     |
| ----------------------- | -------------------------------------------------- |
| 1 · _KatalogServis_     | `python3 katalog_servis/katalog_servis.py`         |
| 2 · _NaručivanjeServis_ | `python3 narucivanje_servis/narucivanje_servis.py` |
| 3 · _PlaćanjeServis_    | `python3 placanje_servis/placanje_servis.py`       |

U četvrtom terminalu pokrenite gateway. Privremene datoteke i PID sprema u mapu `.nginx`.

```bash
→ mkdir -p .nginx
→ nginx -e stderr -p "$PWD/" -c nginx.conf -t
→ nginx -e stderr -p "$PWD/" -c nginx.conf -g 'daemon off;'
```

**Pokretanje s Makefileom**

Uz instalirani NGINX iz mape `examples/5.3` pokrenite `make setup` za pripremu lokalnog Python okruženja, npm ovisnosti i gRPC modula. Zatim pokrenite `make all` da biste pokrenuli sva tri servisa te izgradili i poslužili React klijent kroz gateway na portu `8000`.

Za pokretanje u zasebnim terminalima iz iste mape koristite `make katalog`, `make narucivanje`, `make grpc` i `make gateway`. Ciljevi `make grpc` i `make placanje` pokreću isti servis s HTTP-om i gRPC-om na portovima `8282` i `50051`. Ciljevi `make gateway` i `make client` izgrađuju React klijent i pokreću NGINX. Pomoću `make proto` možete pripremiti gRPC module, a pomoću `make databases` izraditi sve baze.

1. Otvorite [webshop na portu 8000](http://127.0.0.1:8000/). Uključite **Mikroservisi monitoring**, za tipkovnicu odaberite količinu 2 i kliknite **Naruči**. Pronađite HTTP odgovor `202`, broj plaćanja koji je vratila metoda `KreirajPlacanje`, događaj **WebSocket otvoren** na `/ws/placanja/{id}` i prvu poruku sa statusom `na_cekanju`.
2. Kliknite **Simuliraj WS**. Prvo stiže poruka `placeno`, a zatim kroz istu vezu stižu statusi od preuzimanja do dostave, bez novih HTTP zahtjeva za njihovo dohvaćanje. Pratite zelene kvačice i oznaku **WebSocket zatvoren** na kraju. U monitoringu otvorite **JSON tijelo** poruke o pošiljci ili pogledajte **Network → WS** u razvojnim alatima preglednika. Simulaciju možete pokrenuti i iz terminala kao na slici 25. Za plaćanje broj 1 naredba glasi `curl -X POST http://127.0.0.1:8000/placanja/1/potvrdi`.
3. Naručite dva laptopa po početnoj cijeni od 750 € i ponovite naplatu. Usporedite primljeni status `odbijeno` s prethodnim `placeno`. U oba slučaja preglednik primi ishod preko WebSocketa.

## 5.5 Usporedba HTTP-a, WebSocketa i gRPC-a

Stupac **HTTP(S)** prikazuje uobičajeni model zahtjev–odgovor kakav koristimo u webshopu. **gRPC** također koristi HTTP. Preko HTTP/2 prenosi udaljene pozive metoda i njihove poruke.

| Svojstvo                  | <img src="screenshots/http.svg" alt="" width="34" style="vertical-align: middle"> HTTP(S) | <img src="screenshots/ws.png" alt="" width="16" style="vertical-align: middle"> WebSocket | <img src="screenshots/grpc.svg" alt="" width="34" style="vertical-align: middle"> gRPC                           |
| ------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Model komunikacije**    | Klijent šalje zahtjev, a poslužitelj vraća odgovor.                                       | Klijent otvara vezu. Obje strane mogu samostalno slati poruke dok je veza otvorena.       | Klijent poziva udaljenu metodu. Poziv može imati jedan zahtjev i odgovor ili tok poruka u jednom ili oba smjera. |
| **Format podataka**       | Različiti formati, npr. JSON za podatke ili HTML za stranicu.                             | Tekstualne ili binarne poruke, npr. JSON u tekstualnoj poruci.                            | Najčešće binarne poruke kodirane Protobufom.                                                                     |
| **Ugovor**                | HTTP metoda, putanja, statusni kôd i dogovoreni format tijela.                            | Putanja za spajanje te dogovoreni tipovi i sadržaj poruka.                                | Metode i tipovi poruka definirani u `.proto` datoteci. Iz nje se generiraju stubovi.                             |
| **Podrška u pregledniku** | Izravno, primjerice preko `fetch()`.                                                      | Izravno, preko objekta `WebSocket`.                                                       | Preko prilagodbe za preglednik, primjerice gRPC-Web.                                                             |
| **Tipična primjena**      | Dohvat podataka ili slanje zahtjeva za promjenu.                                          | Obavijesti i dvosmjerna komunikacija u stvarnom vremenu.                                  | Pozivi između servisa s tipiziranim ugovorom (definiranim u datoteci `.proto`).                                  |
| **U FIPU Webshopu**       | Preglednik šalje `POST /narudzbe` i dobiva broj narudžbe.                                 | _PlaćanjeServis_ javlja pregledniku da je plaćanje uspjelo ili je odbijeno.               | _NaručivanjeServis_ poziva `KreirajPlacanje` na servisu _PlaćanjeServis_.                                        |

> gRPC je pogodniji za servis-to-service komunikaciju zbog svoje tipizirane prirode i učinkovitog binarnog prijenosa podataka. Međutim, HTTP je jednostavniji za izradu i testiranje.

<div class="page-break"></div>

# Samostalni zadatak za Vježbu 5

Izradite aplikaciju u **mikroservisnoj arhitekturi** na temu po želji. Možete se poslužiti arhitekturom koju ste nacrtali u [zadatku 4.3](#43-zadatak--nacrtajte-proizvoljnu-mikroservisnu-arhitekturu). Odaberite jednu radnju korisnika u čijoj obradi sudjeluju barem dva mikroservisa i implementirajte je u **dvije verzije**.

**Obavezni zahtjevi za obje verzije**

- **Mikroservisi i klijentska aplikacija.** Izradite barem tri mikroservisa s jasno razdvojenim odgovornostima te zasebnu klijentsku aplikaciju. Korisničko sučelje izradite u _frameworku_ po želji. Korisnik kroz sučelje mora moći pokrenuti odabranu radnju i vidjeti njezin ishod. Isto sučelje možete koristiti u obje verzije.
- **Baza podataka po servisu.** Svaki mikroservis mora imati vlastitu internu bazu podataka kojoj samo on izravno pristupa. Možete koristiti SQLite kao u primjerima iz skripte ili drugi sustav za upravljanje bazama podataka po želji.
- **API gateway.** Konfigurirajte [NGINX](#53-api-gateway) kao jedinstvenu ulaznu točku za sve API zahtjeve klijentske aplikacije. NGINX treba svaki zahtjev proslijediti odgovarajućem mikroservisu.
- **Komunikacija između servisa putem gRPC-a.** Barem dva mikroservisa moraju međusobno komunicirati putem gRPC-a. U datoteci `.proto` definirajte ugovor, a zatim u jednom servisu implementirajte udaljenu metodu koju drugi servis poziva.
- **Javni radni prostor u Postmanu (_Public Workspace_).** Uz zadaću priložite poveznicu na javni radni prostor u Postmanu u kojem ste definirali sve HTTP krajnje točke (_endpoints_) za obje verzije aplikacije. Za svaki zahtjev navedite HTTP metodu i URL te, gdje je primjenjivo, parametre, zaglavlja i primjer tijela zahtjeva.
- **Javni GitHub repozitorij.** Uz zadaću priložite poveznicu na javni GitHub repozitorij s izvornim kôdom obje verzije aplikacije. U datoteci `README.md` navedite zasebne upute za pokretanje svake verzije.

**Verzija 1 – Sinkrona komunikacija**

- Prvi servis prima zahtjev korisnika, poziva drugi servis i čeka njegov odgovor.
- Tek kad dobije rezultat obrade, prvi servis vraća konačan ishod koji prikazujete u korisničkom sučelju.

**Verzija 2 – Asinkrona komunikacija i CQRS**

- **Obavezno implementirajte CQRS.** Odvojite naredbe koje mijenjaju stanje sustava od upita koji samo čitaju podatke. Za prikaz stanja zahtjeva koristite zaseban model za čitanje koji ažurirate na temelju događaja.
- Prvi servis zaprima zahtjev i ostavlja poruku koju drugi servis može naknadno preuzeti i obraditi. Korisniku odmah prikažite da je zahtjev zaprimljen.
- Kad drugi servis završi obradu, ažurirajte prikaz u sučelju. Ishod možete dohvaćati periodičkim upitima ili primiti preko WebSocket veze.

_Primjer aplikacije: Rezervacije sjedala u kinu_

- Klijentska aplikacija preko NGINX-a dohvaća popis projekcija i šalje zahtjev za rezervaciju. U obje verzije servis za rezervacije putem gRPC-a provjerava kod servisa za projekcije je li prodaja ulaznica još otvorena. Treći servis upravlja sjedalima.

- U prvoj verziji servis za rezervacije čeka da servis za sjedala provjeri dostupnost i zauzme sjedalo. Korisnik kao odgovor dobiva **„Rezervacija potvrđena”** ili **„Sjedalo je zauzeto”**. U drugoj verziji korisnik prvo vidi **„Zahtjev zaprimljen”**, a konačan ishod saznaje naknadno.

- U drugoj verziji `RezervirajSjedalo` je **naredba**, a `DohvatiStanjeRezervacije` je **upit**. Kad servis za sjedala objavi događaj `SjedaloZauzetoZaRezervaciju`, servis za rezervacije ažurira model za čitanje pa sljedeći upit vraća stanje `POTVRĐENA`.

- **Demonstrirajte obje verzije** tako da iz korisničkog sučelja pokrenete istu radnju. Usporedite što korisnik vidi dok drugi servis obrađuje zahtjev i objasnite u kojem trenutku prvi servis vraća odgovor. Kako bi razlika bila uočljiva, možete usporiti obradu u drugom servisu za nekoliko sekundi.
