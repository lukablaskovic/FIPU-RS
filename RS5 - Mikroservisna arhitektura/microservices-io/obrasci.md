# Katalog obrazaca

[Početak mape](README.md) · [Procjena RS5](procjena-rs5.md)

Za izbor gradiva krenite od granica servisa, podataka i ponašanja poziva pri kvaru. U posljednjoj tablici nalazi se i starije izdanje kataloga pod putanjom `/patterns/cn/`. Dio opisa ondje je na engleskom uz kinesku navigaciju.

[Granice](#arhitekturni-stil-i-granice-servisa) · [Komunikacija](#komunikacija-i-javna-sučelja) · [Transakcije](#vlasništvo-transakcije-i-pouzdane-poruke) · [Upiti](#upiti-i-lokalne-kopije-podataka) · [Otpornost](#pronalaženje-instanci-i-otpornost) · [Testiranje](#testiranje-i-uvid-u-rad-sustava) · [Izdanje CN](#starije-izdanje-cn)

## Arhitekturni stil i granice servisa

| Sažetak | Izvor |
| --- | --- |
| Kazalo povezuje arhitekturne odluke od izbora monolita ili servisa do podataka, komunikacije, isporuke i nadzora. Uz svaku skupinu postavlja pitanje na koje obrasci odgovaraju. | [A pattern language for microservices](https://microservices.io/patterns/) · [alternativna adresa](https://microservices.io/patterns/index.html) |
| Aplikacija se gradi i isporučuje kao jedna cjelina. Opis navodi jednostavnost razvoja i lokalnog rada te ograničenja kada aplikacija i broj timova porastu. | [Monolithic Architecture](https://microservices.io/patterns/monolithic.html) |
| Aplikacija se sastoji od slabo povezanih, neovisno isporučivih servisa. Primjer trgovine prikazuje njihove poslovne odgovornosti, klijente i podatke. | [Microservice Architecture pattern](https://microservices.io/patterns/microservices.html) |
| Početne granice traže se u onome što organizacija mora moći obaviti. Tim oko poslovne sposobnosti dobiva povezane odgovornosti i manje razloga za koordinaciju. | [Decompose by business capability](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html) |
| Servisi se oblikuju prema poddomenama i njihovim modelima. Isti stvarni pojam može imati različita pravila i značenja u različitim kontekstima. | [Decompose by subdomain](https://microservices.io/patterns/decomposition/decompose-by-subdomain.html) |
| Svaki dugotrajan tim vodi jedan ili više servisa. Granice odgovornosti prilagođavaju se samostalnoj isporuci i sposobnostima tima. | [Service per team](https://microservices.io/patterns/decomposition/service-per-team.html) |
| Servis odgovara na sinkroni zahtjev bez čekanja drugog servisa. To se može postići promjenom granice, lokalnim podacima ili asinkronim nastavkom obrade. | [Self-contained service](https://microservices.io/patterns/decomposition/self-contained-service.html) |

## Komunikacija i javna sučelja

| Sažetak | Izvor |
| --- | --- |
| Pristupnik daje vanjskom klijentu jedno sučelje, može usmjeriti ili objediniti pozive. Varijanta Backends for Frontends prilagođava ulaz pojedinoj vrsti klijenta. | [API Gateway / Backends for Frontends](https://microservices.io/patterns/apigateway.html) |
| Klijent poziva udaljenu operaciju i prima rezultat. Dostupnost posluženog zahtjeva i trajanje odgovora ovise i o pozvanom servisu. | [Remote Procedure Invocation (RPI)](https://microservices.io/patterns/communication-style/rpi.html) |
| Servisi razmjenjuju poruke preko kanala. Pošiljatelj i primatelj mogu raditi u različito vrijeme, a dizajn mora obuhvatiti dostavu i obradu ponavljanja. | [Messaging](https://microservices.io/patterns/communication-style/messaging.html) |
| Za komunikaciju se bira protokol koji već opisuje rad u određenoj domeni, primjerice slanje e-pošte ili prijenos medijskog sadržaja. | [Domain-specific protocol](https://microservices.io/patterns/communication-style/domain-specific.html) |
| Potrošač može istu poruku primiti nekoliko puta. U trajnoj pohrani prepoznaje već obrađenu poruku kako bi ponovljena dostava ostavila isti poslovni učinak. | [Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) |

## Vlasništvo, transakcije i pouzdane poruke

| Sažetak | Izvor |
| --- | --- |
| Servis upravlja vlastitim trajnim podacima, a drugi im pristupaju kroz ugovor. Zasebne tablice ili sheme na istoj instanci također mogu provesti tu granicu. | [Database per service](https://microservices.io/patterns/data/database-per-service.html) |
| Više servisa koristi zajedničke tablice i lokalne ACID transakcije. Promjena sheme ili zaključavanje redaka tada može pogoditi više timova i zahtjeva. | [Shared database](https://microservices.io/patterns/data/shared-database.html) |
| Kratka definicija DDD agregata, skupine povezanih objekata s kojima poslovna logika postupa kao s cjelinom. | [Aggregate](https://microservices.io/patterns/data/aggregate.html) |
| Domenski događaj bilježi poslovnu činjenicu koja se već dogodila. Drugi dijelovi sustava mogu reagirati bez dijeljenja internog modela vlasnika. | [Domain event](https://microservices.io/patterns/data/domain-event.html) |
| Poslovna promjena kroz više baza obavlja se nizom lokalnih transakcija. Poslovno odbijanje može pokrenuti kompenzacije, a slijed se vodi orkestracijom ili koreografijom. | [Saga](https://microservices.io/patterns/data/saga.html) |
| Poslovna promjena i poruka za objavu potvrđuju se zajedno u lokalnoj transakciji. Zaseban proces dostavlja poruku, pa primatelj mora podnijeti ponavljanje. | [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) |
| Posrednik periodično čita izlaznu tablicu i objavljuje poruke brokeru. Opis razmatra praktičnu provedbu i očuvanje redoslijeda. | [Polling publisher](https://microservices.io/patterns/data/polling-publisher.html) |
| Posrednik prati transakcijski dnevnik baze i iz potvrđenih promjena objavljuje poruke. Implementacija ovisi o mogućnostima konkretne baze. | [Transaction log tailing](https://microservices.io/patterns/data/transaction-log-tailing.html) |
| Okidač u lokalnoj bazi uz promjenu podataka upisuje događaj u tablicu. Drugi proces iz nje objavljuje događaje primateljima. | [Publish events using database triggers](https://microservices.io/patterns/data/database-triggers.html) |
| Trajni slijed događaja služi kao izvor stanja agregata. Trenutačno stanje rekonstruira se iz zapisanih promjena. | [Event sourcing](https://microservices.io/patterns/data/event-sourcing.html) |
| Stariji opis objašnjava održavanje konzistentnosti reakcijama na događaje. Autor je kasnije za koordinaciju takvih transakcija u katalog uveo Sagu. | [Event-driven architecture](https://microservices.io/patterns/data/event-driven-architecture.html) |

## Upiti i lokalne kopije podataka

| Sažetak | Izvor |
| --- | --- |
| Komponenta poziva servise koji posjeduju potrebne podatke i u memoriji spaja njihove odgovore. Cijena raste s količinom rezultata i brojem ovisnosti. | [API Composition](https://microservices.io/patterns/data/api-composition.html) |
| Za upit se održava zaseban model čitanja koji se može prilagođavati iz događaja više servisa. Dobiva se brz po mjeri oblikovan upit uz dodatnu sinkronizaciju. | [Command Query Responsibility Segregation (CQRS)](https://microservices.io/patterns/data/cqrs.html) |
| Servis koji izvršava naredbu održava lokalnu kopiju potrebnih podataka drugog servisa. Time uklanja sinkroni dohvat, uz mogućnost da kopija privremeno kasni. | [Command-side replica](https://microservices.io/patterns/data/command-side-replica.html) |

## Pronalaženje instanci i otpornost

| Sažetak | Izvor |
| --- | --- |
| Registar povezuje logičko ime servisa s promjenjivim mrežnim adresama njegovih aktivnih instanci. | [Service registry](https://microservices.io/patterns/service-registry.html) |
| Klijent pita registar koje su instance dostupne, bira jednu i izravno joj šalje zahtjev. | [Client-side service discovery](https://microservices.io/patterns/client-side-discovery.html) |
| Klijent šalje zahtjev na poznatu adresu posrednika. Posrednik u registru pronalazi prikladnu instancu i prosljeđuje joj poziv. | [Server-side service discovery](https://microservices.io/patterns/server-side-discovery.html) |
| Instanca se pri pokretanju sama prijavljuje registru te održava ili uklanja svoj zapis tijekom životnog ciklusa. | [Self Registration](https://microservices.io/patterns/self-registration.html) |
| Zaseban proces prati pokrenute instance i prijavljuje ih registru. Registracija je odgovornost infrastrukture. | [3rd Party Registration](https://microservices.io/patterns/3rd-party-registration.html) |
| Nakon niza neuspjeha klijent privremeno prekida pozive problematičnoj ovisnosti. Ograničeni probni pozivi pokazuju kada se promet može obnoviti. | [Circuit Breaker](https://microservices.io/patterns/reliability/circuit-breaker.html) |

## Sigurnost i sastavljanje korisničkog sučelja

| Sažetak | Izvor |
| --- | --- |
| Pristupni token prenosi identitet i podatke potrebne za provjeru dopuštenih radnji kroz više servisa. | [Access token](https://microservices.io/patterns/security/access-token.html) |
| Timovi isporučuju dijelove korisničkog sučelja za svoja poslovna područja, a klijentska ih aplikacija sastavlja u jedan prikaz. | [Client-side UI composition](https://microservices.io/patterns/ui/client-side-ui-composition.html) |
| Svaki servis proizvodi svoj fragment HTML-a. Poslužiteljska strana sastavlja fragmente u dovršenu stranicu za korisnika. | [Server-side page fragment composition](https://microservices.io/patterns/ui/server-side-page-fragment-composition.html) |

## Testiranje i uvid u rad sustava

| Sažetak | Izvor |
| --- | --- |
| Servis se pokreće izdvojeno, uz zamjene za vanjske ovisnosti. Test tako brzo provjerava njegovo ponašanje, a vjernost zamjena ostaje zasebno pitanje. | [Service Component Test](https://microservices.io/patterns/testing/service-component-test.html) |
| Kratka bilješka definira ugovornu provjeru na klijentskoj strani, odnosno može li klijent ispravno komunicirati s pružateljem. | [Consumer-side contract test](https://microservices.io/patterns/testing/consumer-side-contract-test.html) |
| Očekivanja potrošača provjeravaju se protiv pružateljeva API-ja. Takav test može otkriti nekompatibilnu promjenu prije zajedničkog pokretanja aplikacije. | [Service Integration Contract Test](https://microservices.io/patterns/testing/service-integration-contract-test.html) |
| Zapisi svih instanci šalju se u pretraživu središnju pohranu radi istraživanja problema koji prelaze granicu jednog procesa. | [Log aggregation](https://microservices.io/patterns/observability/application-logging.html) |
| Servisi izlažu ili šalju numeričke pokazatelje poput broja zahtjeva i latencije koji se mogu objediniti, prikazati i pratiti kroz vrijeme. | [Application metrics](https://microservices.io/patterns/observability/application-metrics.html) |
| Kontekst istog zahtjeva prenosi se kroz servise. Povezani vremenski rasponi otkrivaju put poziva, trajanje njegovih dijelova i mjesto pogreške. | [Distributed tracing](https://microservices.io/patterns/observability/distributed-tracing.html) |
| Iznimke iz više servisa šalju se zajedničkom sustavu radi grupiranja, obavještavanja i praćenja rješenja. | [Exception tracking](https://microservices.io/patterns/observability/exception-tracking.html) |
| Posebna operacija provjerava može li instanca ispravno raditi. Infrastruktura rezultat koristi za nadzor ili izbor zdravih instanci. | [Health Check API](https://microservices.io/patterns/observability/health-check-api.html) |
| Revizijski zapis bilježi korisničke aktivnosti tako da se poslije može utvrditi tko je obavio neku radnju. | [Audit logging](https://microservices.io/patterns/observability/audit-logging.html) · [alternativna adresa](https://microservices.io/patterns/observability/audit-logging) |
| Bilježenje isporuka i konfiguracijskih promjena omogućuje usporedbu trenutka promjene s pojavom problema u radu. | [Log deployments and changes](https://microservices.io/patterns/observability/log-deployments-and-changes.html) |

## Izgradnja, konfiguracija i isporuka

| Sažetak | Izvor |
| --- | --- |
| Početni projekt daje novom servisu provjerenu strukturu, konfiguraciju izgradnje i integraciju zajedničkih tehničkih funkcija. | [Service Template](https://microservices.io/patterns/service-template.html) |
| Zajednički programski okvir preuzima ponavljajuće tehničke funkcije servisa, primjerice konfiguraciju, provjere zdravlja i telemetriju. | [Microservice chassis](https://microservices.io/patterns/microservice-chassis.html) |
| Adrese i vrijednosti koje se razlikuju među okruženjima zadaju se izvan izgrađenog paketa kako bi se ista verzija mogla različito konfigurirati. | [Externalized configuration](https://microservices.io/patterns/externalized-configuration.html) |
| Više servisnih instanci dijeli isti stroj. Veća iskorištenost resursa dolazi uz moguće natjecanje za memoriju, procesor i zajedničke ovisnosti. | [Multiple service instances per host](https://microservices.io/patterns/deployment/multiple-services-per-host.html) |
| Jedna se instanca servisa smješta na zaseban fizički ili virtualni poslužitelj, što pojednostavljuje izolaciju i nadzor potrošnje. | [Single Service Instance per Host](https://microservices.io/patterns/deployment/single-service-per-host.html) |
| Svaka instanca servisa dobiva zaseban virtualni stroj. Opis uspoređuje izolaciju s resursima i vremenom potrebnim za pokretanje. | [Service Instance per VM](https://microservices.io/patterns/deployment/service-per-vm.html) |
| Svaka instanca servisa pokreće se u vlastitom kontejneru. Paket s ovisnostima olakšava ponovljivo pokretanje i izolaciju. | [Service instance per container](https://microservices.io/patterns/deployment/service-per-container.html) |
| Platforma preuzima pokretanje i skaliranje koda na zahtjev. Tim prihvaća ograničenja izvršnog okruženja i moguću početnu latenciju. | [Serverless deployment](https://microservices.io/patterns/deployment/serverless-deployment.html) |
| Platforma automatizira raspoređivanje, pokretanje i održavanje skupa instanci kao imenovane usluge. | [Service deployment platform](https://microservices.io/patterns/deployment/service-deployment-platform.html) |
| Pomoćni proces isporučuje se uz instancu servisa i obavlja zajedničku tehničku zadaću, primjerice komunikaciju s infrastrukturom. | [Sidecar](https://microservices.io/patterns/deployment/sidecar.html) |
| Mrežni posrednici i upravljački sloj preuzimaju dio usmjeravanja, sigurnosti i telemetrije poziva među servisima. | [Service mesh](https://microservices.io/patterns/deployment/service-mesh.html) |

## Postupna migracija

| Sažetak | Izvor |
| --- | --- |
| Nove funkcije postupno preuzimaju promet i odgovornosti starog sustava. Stari se dio može ukloniti kada prestane služiti korisnicima. | [Strangler application](https://microservices.io/patterns/refactoring/strangler-application.html) |
| Prilagodni sloj prevodi između modela naslijeđenog sustava i modela novog servisa te čuva njihova zasebna značenja. | [Anti-corruption layer](https://microservices.io/patterns/refactoring/anti-corruption-layer.html) |

## Starije izdanje CN

| Sažetak | Izvor |
| --- | --- |
| Starije kazalo obrazaca s kineskom navigacijom, povezanim pojmovima i poveznicama na pojedine opise. | [A pattern language for microservices](https://microservices.io/patterns/cn/) · [alternativna adresa](https://microservices.io/patterns/cn/index.html) |
| Vanjski registrator pri pokretanju i gašenju vodi evidenciju o instancama servisa. | [3rd Party Registration Pattern](https://microservices.io/patterns/cn/3rd-party-registration.html) |
| Na primjeru klijenta trgovine prikazuje zajednički API preko kojega se pristupa pojedinim servisima. | [API gateway pattern](https://microservices.io/patterns/cn/apigateway.html) |
| Klijent pronalazi raspoloživu instancu prije poziva i preuzima odluku kamo će poslati zahtjev. | [Client-side service discovery pattern](https://microservices.io/patterns/cn/client-side-discovery.html) |
| Kratki opis daje primjere protokola specifičnih za jednu domenu, uključujući e-poštu i medijske tokove. | [Domain-specific protocol](https://microservices.io/patterns/cn/communication-style/domain-specific.html) |
| Sažeta starija stranica navodi asinkrone poruke kao način komunikacije servisa i upućuje na primjere posrednika. | [Messaging](https://microservices.io/patterns/cn/communication-style/messaging.html) |
| Kratki opis uvodi poziv udaljene operacije kao oblik komunikacije između servisa. | [Remote Procedure Invocation (RPI)](https://microservices.io/patterns/cn/communication-style/rpi.html) |
| Pod starim imenom Application publishes events opisuje pohranu događaja u lokalnoj transakciji i naknadnu objavu iz tablice. | [Application publishes events](https://microservices.io/patterns/cn/data/application-events.html) |
| Prikazuje zasebne modele za promjenu stanja i čitanje kada podaci pripadaju različitim servisima. | [Command Query Responsibility Segregation (CQRS)](https://microservices.io/patterns/cn/data/cqrs.html) |
| Na primjeru trgovine objašnjava zašto drugi servisi pristupaju podacima vlasnika preko njegova sučelja. | [Database per service](https://microservices.io/patterns/cn/data/database-per-service.html) |
| Okidači u bazi bilježe događaje povezane s izmjenom podataka, a odvojeni proces ih objavljuje. | [Publish events using database triggers](https://microservices.io/patterns/cn/data/database-triggers.html) |
| Stariji opis koristi poslovne događaje za usklađivanje podataka u više servisa. | [Event-driven architecture](https://microservices.io/patterns/cn/data/event-driven-architecture.html) |
| Razmatra pohranjivanje promjena kao događaja iz kojih se ponovno može izvesti stanje. | [Event sourcing](https://microservices.io/patterns/cn/data/event-sourcing.html) |
| Opisuje dijeljenu bazu kao mogućnost za transakcije preko više funkcija i izvor međusobnih ovisnosti. | [Shared database](https://microservices.io/patterns/cn/data/shared-database.html) |
| Objavljivanje događaja temelji na čitanju dnevnika transakcija konkretne baze. | [Transaction log tailing](https://microservices.io/patterns/cn/data/transaction-log-tailing.html) |
| Povezuje odgovornosti pojedinog servisa s poslovnim sposobnostima organizacije. | [Decompose by business capability](https://microservices.io/patterns/cn/decomposition/decompose-by-business-capability.html) |
| Za određivanje granice servisa kreće od pripadne poddomene i njezina modela. | [Decompose by subdomain](https://microservices.io/patterns/cn/decomposition/decompose-by-subdomain.html) |
| Prikazuje mogućnosti za smještaj više servisnih instanci na istom domaćinu. | [Multiple service instances per host pattern](https://microservices.io/patterns/cn/deployment/multiple-services-per-host.html) |
| Predstavlja pokretanje servisnog koda na infrastrukturi koja za tim upravlja potrebnim resursima. | [Serverless deployment](https://microservices.io/patterns/cn/deployment/serverless-deployment.html) |
| Predstavlja platformu koja automatizira postavljanje i upravljanje instancama servisa. | [Service deployment platform](https://microservices.io/patterns/cn/deployment/service-deployment-platform.html) |
| Uspoređuje prednosti i troškove zasebnog kontejnera za svaku instancu. | [Service instance per container pattern](https://microservices.io/patterns/cn/deployment/service-per-container.html) |
| Opisuje pakiranje i izvršavanje instance na zasebnom virtualnom stroju. | [Service Instance per VM pattern](https://microservices.io/patterns/cn/deployment/service-per-vm.html) |
| Uspoređuje izolaciju instance na posebnom domaćinu s alternativom dijeljenja resursa. | [Single Service Instance per Host pattern](https://microservices.io/patterns/cn/deployment/single-service-per-host.html) |
| Konfiguracijske parametre zahtijevane u pojedinom okruženju odvaja od koda servisa. | [Externalized configuration](https://microservices.io/patterns/cn/externalized-configuration.html) |
| Predstavlja zajednički okvir za tehničke funkcije koje bi se inače ponavljale u svakom servisu. | [Microservice chassis](https://microservices.io/patterns/cn/microservice-chassis.html) |
| Kineski prikaz mikroservisne arhitekture s primjerom internetske trgovine i pitanjima o podjeli, konzistentnosti i upitima. | [Microservice Architecture pattern](https://microservices.io/patterns/cn/microservices.html) |
| Kineski prikaz aplikacije koju tim gradi i isporučuje kao jedan paket. | [Monolithic Architecture pattern](https://microservices.io/patterns/cn/monolithic.html) |
| Zajedničko prikupljanje zapisa služi istraživanju rada više servisnih instanci. | [Log aggregation](https://microservices.io/patterns/cn/observability/application-logging.html) |
| Opisuje instrumentiranje servisa i objedinjavanje mjerenja njihova rada. | [Application metrics](https://microservices.io/patterns/cn/observability/application-metrics.html) |
| Posebna evidencija čuva trag radnji korisnika nad sustavom. | [Audit logging](https://microservices.io/patterns/cn/observability/audit-logging.html) |
| Isti zahtjev prati kroz više servisa pomoću identifikatora i zapisa o pojedinim pozivima. | [Distributed tracing](https://microservices.io/patterns/cn/observability/distributed-tracing.html) |
| Predstavlja centralno prikupljanje i praćenje iznimaka iz aplikacije. | [Exception tracking](https://microservices.io/patterns/cn/observability/exception-tracking.html) |
| Opisuje zasebnu provjeru zdravlja pojedine instance. | [Health Check](https://microservices.io/patterns/cn/observability/health-check-api.html) |
| Objašnjava prekid ponavljanih poziva prema neispravnoj udaljenoj ovisnosti. | [Circuit Breaker](https://microservices.io/patterns/cn/reliability/circuit-breaker.html) |
| Opisuje predaju identiteta klijenta servisima pomoću pristupnog tokena. | [Access token](https://microservices.io/patterns/cn/security/access-token.html) |
| Kineski opis postupka kojim se instanca sama prijavljuje registru. | [Self Registration pattern](https://microservices.io/patterns/cn/self-registration.html) |
| Kineski prikaz usmjeravanja u kojem posrednik pronalazi i bira instancu. | [Server-side service discovery pattern](https://microservices.io/patterns/cn/server-side-discovery.html) |
| Kineski opis registra i podataka o mrežnim lokacijama pokrenutih instanci. | [Service registry pattern](https://microservices.io/patterns/cn/service-registry.html) |
| Objašnjava kako se ponašanje jednog servisa provjerava uz zamjene za njegove ovisnosti. | [Service Component Test](https://microservices.io/patterns/cn/testing/service-component-test.html) |
| Povezuje očekivanja klijenta s testom ugovora koji mora zadovoljiti izloženi API. | [Service Integration Contract Test](https://microservices.io/patterns/cn/testing/service-integration-contract-test.html) |
| Prikazuje sastavljanje jednog zaslona iz dijelova pojedinih servisa na klijentu. | [Client-side UI composition](https://microservices.io/patterns/cn/ui/client-side-ui-composition.html) |
| Prikazuje sastavljanje HTML stranice iz fragmenata koje proizvode različiti servisi. | [Server-side page fragment composition](https://microservices.io/patterns/cn/ui/server-side-page-fragment-composition.html) |
