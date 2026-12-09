# Vodiči i ostale stranice

[Početak mape](README.md) · [Procjena RS5](procjena-rs5.md)

Vodiči o granicama servisa i izdvajanju Dostave iz FTGO-a najizravnije se nadovezuju na FIPU Webshop. Nacrti iz autorove mape `draftZZZ` imaju vlastiti odjeljak jer su pojedini opisi tek predlošci.

## Ulazi u portal i izvori za nastavu

| Sažetak | Izvor |
| --- | --- |
| Početna stranica definira mikroservise kroz slabu povezanost i neovisnu isporuku te vodi na obrasce, granice servisa i postupnu migraciju. | [What are microservices?](https://microservices.io/index.html) |
| Ulaz u pojmovnik, sile koje utječu na granice servisa, model skaliranja i ostale tematske vodiče. | [Microservices articles](https://microservices.io/articles/) · [alternativna adresa](https://microservices.io/articles/index.html) |
| Kronološki popis autorovih objava. U lokalnoj su arhivi sažeci svih 319 stavki, od otvaranja bloga do završne objave iz studenoga 2026. | [All articles](https://microservices.io/all-posts.html) |
| Hijerarhija oznaka i abecedni popis označenog sadržaja. Pojedine teme se preklapaju, a stranica izričito navodi da je označavanje u tijeku. | [Index of all content](https://microservices.io/tags/) · [alternativna adresa](https://microservices.io/tags/index.html) |
| Radni pojmovnik definira operaciju, naredbu, komponentu, arhitekturni stil i mjere isporuke DORA. | [Microservice Architecture Glossary](https://microservices.io/articles/glossary.html) · [alternativna adresa](https://microservices.io/articles/glossary) |
| Jedanaest pravila povezuje arhitekturu s isporukom, organizacijom timova, iskustvom razvijatelja i uvidom u rad sustava. | [About the microservices rules: what good looks like](https://microservices.io/articles/microservices-rules/) · [alternativna adresa](https://microservices.io/articles/microservices-rules/index.html) |
| Kocka skaliranja razlikuje umnožavanje istih instanci, funkcionalnu podjelu i raspodjelu po podacima ili korisniku. | [The Scale Cube](https://microservices.io/articles/scalecube.html) |
| Jednostranični dijagram grupira obrasce i strelicama povezuje probleme, moguća rješenja i njihove nastavke. | [The Microservice Architecture Pattern Language (PDF)](https://microservices.io/i/MicroservicePatternLanguage.pdf) |
| Tematski izbor predavanja s poveznicama na slajdove i snimke o granicama, podacima, testiranju i migraciji. | [Microservices presentations](https://microservices.io/presentations/) · [alternativna adresa](https://microservices.io/presentations/index.html) |
| Radna stranica o strategiji testiranja povezuje predavanje, piramidu testova i ograničenja sporih provjera cijelog sustava. | [Testing microservices (Work in progress)](https://microservices.io/testing/) · [alternativna adresa](https://microservices.io/testing/index.html) |
| Bibliografija i zbirka vanjskih poveznica na knjige, članke, događaje i snimke više autora. | [Microservices resources](https://microservices.io/resources/) · [alternativna adresa](https://microservices.io/resources/index.html) |
| Kazalo dostupnih prijevoda, među kojima su tekstovi na korejskom. Stavke vode i izvan glavne domene. | [Microservices in other languages](https://microservices.io/translations/) · [alternativna adresa](https://microservices.io/translations/index.html) |

## Kada izdvojiti odgovornost u servis

| Sažetak | Izvor |
| --- | --- |
| Manje i modularne komponente smanjuju opseg koda koji razvijatelj mora razumjeti i mijenjati u jednom koraku. | [Dark energy force: simple components](https://microservices.io/articles/dark-energy-dark-matter/dark-energy/simple-components.html) |
| Granice se mogu povući tako da tim može odlučivati, provjeravati promjene i isporučivati bez čestog čekanja drugog tima. | [Dark energy force: team autonomy](https://microservices.io/articles/dark-energy-dark-matter/dark-energy/team-autonomy.html) |
| Kratko vrijeme od izmjene do provjerene isporuke može opravdati izdvajanje dijela sustava s neovisnim postupkom izgradnje i testiranja. | [Dark energy force: fast deployment pipeline](https://microservices.io/articles/dark-energy-dark-matter/dark-energy/fast-deployment-pipeline.html) |
| Poddomenu može biti korisno izdvojiti kada za njezine zahtjeve postoji opravdan razlog za drukčiji jezik, biblioteku ili tehnološki skup. | [Dark energy force: multiple technology stacks](https://microservices.io/articles/dark-energy-dark-matter/dark-energy/multiple-technology-stacks.html) |
| Različita očekivanja u pogledu opterećenja, resursa ili propisa mogu opravdati razdvajanje dijelova aplikacije. | [Dark energy force: segregate by characteristics](https://microservices.io/articles/dark-energy-dark-matter/dark-energy/segregate-by-characteristics.html) |

## Kada zadržati odgovornosti zajedno

| Sažetak | Izvor |
| --- | --- |
| Broj sudionika i razmijenjenih poruka određuje koliko je teško razumjeti jednu operaciju. Izvor razmatra kada suradnju pojednostavniti. | [Dark matter force: simple interactions](https://microservices.io/articles/dark-energy-dark-matter/dark-matter/simple-interactions.html) |
| Učestali ili podatkovno veliki mrežni pozivi povećavaju latenciju i trošak. Zajednički smještaj funkcija zadržava komunikaciju lokalnom. | [Dark matter force: efficient interactions](https://microservices.io/articles/dark-energy-dark-matter/dark-matter/efficient-interactions.html) |
| Smještaj povezanih promjena u jednu lokalnu ACID transakciju pojednostavnjuje očuvanje pravila. Podjela može tražiti drukčiji model konzistentnosti. | [Dark matter force: prefer ACID over BASE](https://microservices.io/articles/dark-energy-dark-matter/dark-matter/prefer-acid-over-base.html) |
| Zahtjev koji sinkrono čeka druge servise nasljeđuje dio njihove nedostupnosti. Pomicanje granice može ukloniti tu ovisnost. | [Dark matter force: minimize runtime coupling](https://microservices.io/articles/dark-energy-dark-matter/dark-matter/minimize-runtime-coupling.html) |
| Ako poslovne promjene stalno zahvaćaju dva servisa, njihove granice ili ugovori mogu prisiliti timove na zajedničke izmjene. | [Dark matter force: minimize design-time coupling](https://microservices.io/articles/dark-energy-dark-matter/dark-matter/minimize-design-time-coupling.html) |

## FTGO i izdvajanje Dostave

| Sažetak | Izvor |
| --- | --- |
| Vodič za migraciju na primjeru FTGO-a opisuje kada dodati novu funkciju u servis i kako izdvojiti postojeću funkciju iz monolita. | [Refactoring a monolith to microservices](https://microservices.io/refactoring/) · [alternativna adresa](https://microservices.io/refactoring/index.html) |
| Kazalo studije FTGO vodi od početnog stanja monolita kroz pet provedbenih koraka izdvajanja Dostave. | [Example of extracting a service from monolith](https://microservices.io/refactoring/example-of-extracting-a-service.html) |
| Početno stanje pokazuje kako su narudžba, dostavljač i podaci o dostavi isprepleteni u istim modulima i entitetima. | [Extracting the Delivery Service - Step 0, AS-IS architecture](https://microservices.io/refactoring/extract-service-delivery-service-step-0.html) |
| Kod dostave prvo se izdvaja u zaseban modul unutar monolita, s vlastitim sučeljem prema ostatku aplikacije. | [Extracting the Delivery Service - Step 1, Split the code](https://microservices.io/refactoring/extract-service-delivery-service-step-1.html) |
| Slijed migracija odvaja podatke Dostave i omogućuje da postojeća aplikacija nastavi raditi dok se model mijenja. | [Extracting the Delivery Service - Step 2, Split the database](https://microservices.io/refactoring/extract-service-delivery-service-step-2.html) |
| Definira se samostalni servis, njegovo testiranje i zamjena dijela sinkronizacije događajima. | [Extracting the Delivery Service - Step 3, Define standalone Delivery Service](https://microservices.io/refactoring/extract-service-delivery-service-step-3.html) |
| Posrednički sloj preusmjerava operacije dostave na novu implementaciju. Odabir stare ili nove provedbe omogućuje postupan prijelaz. | [Extracting the Delivery Service - Step 4, Using new Delivery Service](https://microservices.io/refactoring/extract-service-delivery-service-step-4.html) |
| Nakon prebacivanja odgovornosti iz monolita se uklanjaju suvišni kod i veze prema staroj provedbi dostave. | [Extracting the Delivery Service - Step 5, Removing obsolete code from the monolith](https://microservices.io/refactoring/extract-service-delivery-service-step-5.html) |

## Radni nacrti o monolitima

| Sažetak | Izvor |
| --- | --- |
| Radno kazalo nacrta o strukturi monolita, suradnji modula i opsegu transakcija. | [Monolithic architecture patterns](https://microservices.io/articles/draftZZZ/monolith-patterns/) |
| Nacrt razmatra organiziranje jednog isporučivog sustava u tehničke slojeve i učinak takve podjele na poslovnu promjenu. | [Layered monolith](https://microservices.io/articles/draftZZZ/monolith-patterns/layered-monolith.html) |
| Nedovršeni nacrt organizira module oko poslovnih poddomena i uspoređuje tu organizaciju sa slojevitim monolitom. | [Modular monolith](https://microservices.io/articles/draftZZZ/monolith-patterns/modular-monolith.html) |
| Nacrt odvaja javno sučelje domenskog modula od njegove implementacije radi manjeg opsega ponovne izgradnje. | [API Module](https://microservices.io/articles/draftZZZ/monolith-patterns/api-module.html) |
| Primjeri Gradle ovisnosti pokazuju kada promjena u modulu pokreće ponovnu izgradnju njegovih izravnih i neizravnih potrošača. | [case implementation dependency](https://microservices.io/articles/draftZZZ/monolith-patterns/build-time-coupling.html) |
| Nacrt predlaže komunikaciju objavom i obradom događaja između modula te otvara pitanje granice transakcije. | [Event-based collaboration](https://microservices.io/articles/draftZZZ/monolith-patterns/event-based-collaboration.html) |
| Nedovršena skica o sinkronom pozivu između modula povezuje način suradnje s opsegom transakcije. | [Synchronous collaboration](https://microservices.io/articles/draftZZZ/monolith-patterns/synchronous-collaboration.html) |
| Radna bilješka razmatra izvedbu jedne operacije kroz više lokalnih transakcija, po jednu u svakom modulu. | [Transaction per module](https://microservices.io/articles/draftZZZ/monolith-patterns/transaction-per-module.html) |
| Sažet nacrt predlaže jednu transakciju za cijelu operaciju koja može obuhvatiti više modula istog monolita. | [Transaction per operation](https://microservices.io/articles/draftZZZ/monolith-patterns/transaction-per-operation.html) |
| Prazan predložak s mjestima za kontekst, problem, sile, rješenje i posljedice obrasca. | [Predložak opisa obrasca](https://microservices.io/articles/draftZZZ/monolith-patterns/pattern-template.html) |

## Radionice, knjiga i novosti

| Sažetak | Izvor |
| --- | --- |
| Ulaz u materijale za učenje, praktičnu izgradnju i procjenu aplikacije pri uvođenju mikroservisa. | [Adopt the microservice architecture](https://microservices.io/adopt/) · [alternativna adresa](https://microservices.io/adopt/index.html) |
| Stranica knjige Microservices Patterns vodi na sadržaj, izdavača i prijevode. | [Microservices patterns](https://microservices.io/book.html) · [alternativna adresa](https://microservices.io/book) |
| Materijali radionice RedisConf povezuju Redis, Eventuate Tram, Sagu i CQRS s oglednom aplikacijom. | [Redisconf 2019 microservice architecture workshop](https://microservices.io/conferences/redisconf2019.html) |
| Materijali s YOW-a prikazuju primjenu poruka za izvedbu transakcija i upita preko granica servisa. | [YOW 2018 conference presentation](https://microservices.io/conferences/yow2018.html) |
| Autorov raspored predavanja s opisima tema i uputnicama na ranija izlaganja. Datumi na izvorniku mijenjaju se. | [Upcoming talks](https://microservices.io/articles/upcoming-talks.html) |
| Dnevnik sadržajnih izmjena portala bilježi dodavanje i uređivanje stranica i poveznica. | [What's new?](https://microservices.io/whats-new.html) |

## Autor, kontakt i povijesna platforma

| Sažetak | Izvor |
| --- | --- |
| Biografija Chrisa Richardsona, njegove knjige i podaci o tome čime se bavi kao arhitekt i predavač. | [About microservices.io](https://microservices.io/about.html) |
| Stranica s poveznicom na obrazac za kontakt s autorom. | [Contact](https://microservices.io/contact.html) |
| Potvrdna stranica nakon slanja kontaktnog obrasca. Isti se sadržaj pojavljuje i u starom odjeljku platforme. | [Thanks](https://microservices.io/contactthanks.html) · [druga adresa](https://microservices.io/platform/contactthanks.html) |
| Autor javlja da je platforma za procjenu arhitekture ugašena i upućuje na druge oblike pomoći. Starije objave o prijavi treba čitati kao povijesne. | [Microservices Assessment Platform](https://microservices.io/platform/) · [alternativna adresa](https://microservices.io/platform/index.html) |
| Povijesni prikaz upitnika za procjenu arhitekture, procesa i organizacije, pojedinačno ili timski. | [The Microservice Architecture Assessment](https://microservices.io/platform/microservice-architecture-assessment.html) |
| Obrazac za kontakt iz nekadašnjeg odjeljka za procjenu mikroservisne arhitekture. | [Contact](https://microservices.io/platform/contact.html) |
