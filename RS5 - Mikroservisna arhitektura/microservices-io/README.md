# Microservices.io — mapa za RS5

Pregled od 8. prosinca 2026. Svih **319 objava** iz arhive Chrisa Richardsona ima lokalni sažetak na hrvatskom i poveznicu na izvornik. Mapa obuhvaća i katalog obrazaca, vodiče, prijevode, tematska kazala te javno vidljiv dio izdanja Premium. Za pripremu nastave krenite od [procjene RS5 i primjera iz webshopa](procjena-rs5.md).

## Gdje što pronaći

| Zbirka | Što sadrži |
| --- | --- |
| [Katalog obrazaca](obrasci.md) | 58 stranica glavnog kataloga i 42 stranice starijeg izdanja CN, uključujući njihova kazala. Grupirane su prema pitanju koje arhitekt rješava. |
| [Vodiči i ostale stranice](vodici.md) | Granice servisa, kocka skaliranja, pojmovnik, dijagram obrazaca u PDF-u, izdvajanje Dostave iz FTGO-a korak po korak, radni nacrti o monolitima i materijali autora. |
| [Objave 2014.–2019.](objave-2014-2019.md) | 74 objave. Nastanak kataloga, prva iskustva, pogreške pri uvođenju mikroservisa i serijal o sagama. |
| [Objave 2020.–2023.](objave-2020-2023.md) | 119 objava. Kada odabrati mikroservise, idempotentnost, neovisna isporuka, granice servisa i modularni monolit. |
| [Objave 2024.–2026.](objave-2024-2026.md) | 126 objava. Testiranje, platforme, autorizacija, organizacija timova, metrike i razvoj s generativnim alatima. |
| [Tematska kazala i provjera adresa](kazala-i-poveznice.md) | Sve 92 oznake s brojem pripadajućih stavki, alternativne adrese kazala, preusmjerenja i nedostupne poveznice. |
| [Microservices.io Premium](premium.md) | 67 objava na autorovoj poddomeni. Uz svaku je navedeno je li dostupan cijeli tekst, uvod ili samo naslov. |

## Kako iz webshopa doći do odgovarajućeg obrasca

| Pitanje za studente | Što usporediti u RS5 | Čitanje |
| --- | --- | --- |
| Tko određuje današnju cijenu, a tko zna po kojoj je cijeni kupac naručio tipkovnicu prošli tjedan? | Katalog vodi aktualnu cijenu. Naručivanje čuva cijenu po kojoj je kupnja ugovorena. | [Poslovne sposobnosti](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html) · [Baza po servisu](https://microservices.io/patterns/data/database-per-service.html) |
| Može li tim promijeniti Katalog samostalno? Što će kupac moći napraviti dok je Katalog ugašen? | Promjena privatnog stupca, promjena javnog polja `cijena_eur` i nedostupnost procesa imaju tri različite posljedice. | [Povezanost pri razvoju i pri izvršavanju](https://microservices.io/post/architecture/2023/03/28/microservice-architecture-essentials-loose-coupling.html) · [Neovisna isporuka](https://microservices.io/post/architecture/2022/05/04/microservice-architecture-essentials-deployability.html) |
| Tko dovršava kupnju ako je narudžba spremljena, a odgovor Plaćanja izostane? | Naručivanje može zadržati zapis bez identifikatora plaćanja. Student mora odrediti tko nastavlja obradu i kako će ustanoviti konačni ishod. | [Saga](https://microservices.io/patterns/data/saga.html) · [Orkestracija i koreografija](https://microservices.io/post/sagas/2019/08/04/developing-sagas-part-2.html) |
| Kako osigurati da se događaj objavi nakon potvrđenog upisa i da ga ponavljanje ne naplati dvaput? | U trajnu pohranu ulaze poslovni zapis i namjera slanja. Potrošač prepoznaje već obrađenu poruku. | [Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html) · [Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) |
| Kako kupac na jednom zaslonu dobiva narudžbu i status plaćanja? | Za povremeni pregled mogu se spojiti odgovori dvaju API-ja. Za zahtjevan, čest upit može se održavati poseban model čitanja. | [API Composition](https://microservices.io/patterns/data/api-composition.html) · [CQRS](https://microservices.io/patterns/data/cqrs.html) |
| Kako otkriti da nova verzija Kataloga kvari kupnju? Kako pronaći uzrok već usporene kupnje? | Prije isporuke provjerava se dogovor Naručivanja i Kataloga. Tijekom rada prate se pozivi istog zahtjeva. | [Ugovorni test](https://microservices.io/patterns/testing/service-integration-contract-test.html) · [Distributed Tracing](https://microservices.io/patterns/observability/distributed-tracing.html) |

Grananje koje povezuje podatkovne obrasce može se čitati od javnog zahtjeva prema poslu koji servis mora obaviti.

```mermaid
flowchart TD
    DB["Svaki servis upravlja svojim podacima"] --> W["Naredba mijenja stanje u više servisa"]
    DB --> Q["Upit treba podatke iz više servisa"]
    W --> S["Saga koordinira lokalne transakcije"]
    S --> O["Ako korak mora pouzdano objaviti poruku, koristi outbox"]
    O --> I["Potrošač podnosi ponovnu dostavu"]
    Q --> A["API Composition spaja odgovore pri čitanju"]
    Q --> C["CQRS može održavati unaprijed pripremljen prikaz"]
```

## Opseg i provjera

Na glavnoj domeni pregled je krenuo od 568 adresa u XML sitemapu, od početne stranice, kataloga obrazaca i oba javna kazala. Svaka pronađena interna poveznica na stranicu praćena je dok se više nisu pojavljivale nove adrese. Svih 319 datiranih objava podudara se sa stavkama autorove kronološke arhive, uključujući svih deset objava iz RSS-a. Oznake se preklapaju i imaju vlastito kazalo. [Izvorni sitemap](https://microservices.io/sitemap.xml) · [Sve objave](https://microservices.io/all-posts.html) · [Kazalo sadržaja i oznaka](https://microservices.io/tags/index.html) · [RSS](https://microservices.io/feed.xml)

| Ishod provjere glavne domene | Broj adresa |
| --- | ---: |
| Različiti HTML dokumenti prema sadržaju odgovora, uključujući jezična izdanja, kazala i tehničku potvrdu domene | 563 |
| Dodatne adrese s bajt-po-bajt identičnim dokumentom, navedene uz osnovnu adresu | 107 |
| HTML stranice koje preusmjeravaju preglednik | 4 |
| HTTP preusmjerenja | 4 |
| Povezane stranice koje vraćaju HTTP 404 | 12 |
| PDF s kartom obrazaca | 1 |
| **Ukupno provjerenih adresa na glavnoj domeni** | **691** |

Na poddomeni Premium pregledana su četiri javna podkazala, poveznice s glavnog portala i sve povezane stranice arhive i autorova kazala. Od 87 provjerenih adresa 83 vratile su HTML, a četiri su preusmjerenja. Među 67 objava jedna je u cijelosti javna, 65 traži plaćenu pretplatu, a jedna prijavu člana. Sažetak svake ograničene objave temelji se na onome što je poslužitelj prikazao javnom čitatelju. [Premium sitemap](https://premium.microservices.io/sitemap.xml) · [Premium arhiva](https://premium.microservices.io/)

U brojanju su objedinjeni HTTP i HTTPS, početna adresa `/` i `/index.html`, fragmenti iste stranice i parametri za praćenje. Slike, skripte i stilovi pripadaju stranici koja ih koristi. Vanjske knjige, repozitoriji, snimke i registracijski obrasci ostaju izvori na koje autor upućuje. Brojevi vrijede za javno oglašene i interno povezane adrese pronađene na datum pregleda.
