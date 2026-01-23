# Theoretical Background - ISO 27001:2022 Evidence Portal

## 1. Uvod u ISO 27001:2022

### 1.1 Što je ISO 27001?

ISO/IEC 27001:2022 je međunarodni standard koji specificira zahtjeve za uspostavu, implementaciju, održavanje i kontinuirano poboljšanje sustava upravljanja informacijskom sigurnošću (ISMS - Information Security Management System). Standard predstavlja globally priznati okvir za zaštitu informacijskih sredstava organizacije kroz sustavni pristup upravljanju rizicima.

Najnovija verzija standarda, objavljena u veljači 2022. godine, donosi značajne promjene u odnosu na prethodnu verziju iz 2013. godine, posebice u strukturi i broju kontrola u Aneksu A.

### 1.2 Struktura standarda

ISO 27001:2022 sastoji se od dva glavna dijela:

**Klauzule 4-10 (Zahtjevi)**
Ovih sedam klauzula definiraju obavezne zahtjeve za ISMS:
- **Klauzula 4**: Kontekst organizacije
- **Klauzula 5**: Vodstvo
- **Klauzula 6**: Planiranje
- **Klauzula 7**: Podrška
- **Klauzula 8**: Operacije
- **Klauzula 9**: Evaluacija performansi
- **Klauzula 10**: Poboljšanje

**Aneks A (Kontrole)**
Aneks A sadrži 93 kontrole organizirane u četiri tematske kategorije:
- **Organizacijske kontrole** (37 kontrola): Politike, procedure, uloge i odgovornosti
- **Kontrole vezane uz ljude** (8 kontrola): Zapošljavanje, obuka, svijest
- **Fizičke kontrole** (14 kontrola): Zaštita prostora, opreme, sredstava
- **Tehnološke kontrole** (34 kontrole): Tehnička zaštita sustava i podataka

## 2. Proces certifikacije i uloga dokaza

### 2.1 Faze certifikacijskog procesa

Certifikacija prema ISO 27001 odvija se kroz nekoliko faza:

1. **Priprema dokumentacije**: Organizacija razvija politike, procedure i dokaze usklađenosti
2. **Faza 1 audita (Document Review)**: Auditori pregledavaju dokumentaciju
3. **Faza 2 audita (Implementation Audit)**: Auditori verificiraju implementaciju na terenu
4. **Izdavanje certifikata**: Ako je organizacija usklađena, izdaje se certifikat valjan 3 godine
5. **Nadzorni auditi**: Godišnji auditi tijekom valjanosti certifikata
6. **Recertifikacija**: Nakon 3 godine, proces se ponavlja

### 2.2 Vrste dokaza koje auditori očekuju

Auditori traže objektivne dokaze (engl. *objective evidence*) koji demonstriraju usklađenost s kontrolama. Prihvatljivi oblici dokaza uključuju:

- **Dokumenti**: Politike, procedure, upute, zapisnici
- **Zapisi**: Logovi, izvještaji, potvrde o obuci
- **Slike zaslona**: Konfiguracije sustava, dashboard-ovi
- **Fizička evidencija**: Fotografije prostora, opreme, sigurnosnih mehanizama
- **Atestacije**: Pisane izjave odgovornih osoba
- **Konfiguracije**: Izvozi postavki iz sustava
- **Rezultati testova**: Penetracijski testovi, provjere ranjivosti
- **Metapodaci**: Informacije o vlasništvu, verzijama, datumima pregleda

### 2.3 Karakteristike kvalitetnih dokaza

Kvalitetan dokaz mora biti:

- **Relevantan**: Direktno odgovara zahtjevu kontrole
- **Vjerodostojan**: Dolazi iz pouzdanog izvora
- **Aktualan**: Unutar vremenskog okvira primjenjivosti
- **Potpun**: Pokriva sve aspekte kontrole
- **Razumljiv**: Jasan je auditorima koji nisu stručnjaci za specifično područje
- **Zaštićen**: Osjetljivi podaci su anonimizirani ili maskirani

## 3. Izazovi upravljanja dokazima

### 3.1 Fragmentacija dokaza

Organizacije često pohranjuju dokaze na različitim lokacijama:
- Dokumenti u sustavima za upravljanje dokumentima
- Slike zaslona u osobnim mapama zaposlenika
- Politike u SharePoint-u ili Google Drive-u
- Tehnički zapisi u SIEM-ovima i monitoring alatima
- Email potvrde u inbox-ovima

Ova fragmentacija otežava:
- Brzu pripremu za audit
- Praćenje ažurnosti dokaza
- Identifikaciju nedostataka u pokrivenosti
- Predaju dokaza auditorima

### 3.2 Problem svježine dokaza

Različite kontrole zahtijevaju različite frekvencije ažuriranja:
- **Mjesečno**: Pregledi pristupnih prava kritičnim sustavima
- **Kvartalno**: Pregledi pristupa povlaštenim računima
- **Polugodinše**: Pregledi firewall pravila
- **Godišnje**: Obuke zaposlenika o informacijskoj sigurnosti
- **Jednom (ili ad-hoc)**: Dokumenti politika (do sljedeće revizije)

Organizacije često nemaju sustavni pristup praćenju kada dokazi "istječu" i trebaju biti osvježeni.

### 3.3 Nedostatak smjernica

Mnoge organizacije, posebice one koje prvi put prolaze kroz certifikaciju, ne znaju:
- Koji format dokaza je najprikladniji za određenu kontrolu
- Koliko dokaza je dovoljno
- Koje osjetljive informacije treba maskirati
- Kako strukturirati dokaze da budu auditor-friendly

## 4. Digitalizacija compliance procesa

### 4.1 Prednosti digitalnih portala za dokaze

Digitalni portal za upravljanje dokazima nudi:

- **Centralizaciju**: Svi dokazi na jednom mjestu
- **Strukturiranost**: Jasno mapiranje dokaza na zahtjeve standarda
- **Automatizaciju**: Praćenje ažurnosti i upozorenja o isteku
- **Standardizaciju**: Ujednačen format i kvaliteta dokaza
- **Efikasnost**: Brža priprema za audit
- **Transparentnost**: Jasna vidljivost statusa usklađenosti
- **Suradnju**: Više korisnika može doprinositi dokazima
- **Sljedivost**: Povijest izmjena i verzioniranje
- **Izvoz**: Brzo generiranje paketa za auditore

### 4.2 Ključne funkcionalnosti

Moderni portal za upravljanje dokazima ISO 27001 trebao bi podržavati:

1. **Katalog zahtjeva**: Strukturirana baza svih klauzula i kontrola
2. **Multimodalni unos**: Različiti tipovi dokaza (datoteke, linkovi, tekst, slike)
3. **Metapodaci**: Datum unosa, vlasnik, datum isteka, status
4. **Pretraživanje i filtriranje**: Brzo pronalaženje specifičnih zahtjeva
5. **Dashboard**: Vizualni prikaz pokrivenosti i statusa
6. **Upozorenja**: Notifikacije o skorom isteku dokaza
7. **Smjernice**: Ugrađene preporuke za svaku kontrolu
8. **Audit trail**: Zapis svih akcija i izmjena
9. **Export funkcionalnost**: Generiranje paketa za auditore
10. **Kontrola pristupa**: Različite razine ovlasti korisnika

### 4.3 Tehnološki pristup

Portal može biti implementiran kao:

- **Web aplikacija**: Pristupačna putem browsera, ne zahtijeva instalaciju
- **Cloud-based**: Dostupna s bilo koje lokacije
- **Responzivna**: Funkcionalna na različitim uređajima
- **API-driven**: Mogućnost integracije s drugim sustavima
- **Single-page application (SPA)**: Brzo i fluid korisničko iskustvo

## 5. Mapiranje kontrola na praktične dokaze

### 5.1 Primjeri mapiranja po kategorijama

**Organizacijske kontrole - primjeri:**
- **A.5.1 (Politike informacijske sigurnosti)**: PDF dokumenti politika, zapisi o pregledima
- **A.5.7 (Threat intelligence)**: Screenshot subscribanih servisa, izvještaji o prijetnjama
- **A.5.23 (Informacijska sigurnost pri korištenju cloud servisa)**: Ugovori s cloud providerima, security addendum-i

**Kontrole ljudi - primjeri:**
- **A.6.2 (Uvjeti zapošljavanja)**: Ugovori s NDA klauzulama
- **A.6.3 (Obuka i osvješćivanje)**: Certifikati obuka, rezultati testova, evidencija pristupa e-learning platformi

**Fizičke kontrole - primjeri:**
- **A.7.2 (Fizički ulaz)**: Fotografije pristupnih kontrola, log pristupa
- **A.7.4 (Nadzor fizičke sigurnosti)**: Screenshot postavki CCTV sustava, fotografije kamera

**Tehnološke kontrole - primjeri:**
- **A.8.3 (Backup)**: Screenshot backup konfiguracije, test restore izvještaj
- **A.8.5 (Sigurna autentifikacija)**: Screenshot MFA postavki, politike lozinki
- **A.8.20 (Monitoring mrežne aktivnosti)**: Dashboard SIEM sustava, primjer alerta

### 5.2 Kadencije osvježavanja dokaza

| Tip dokaza | Tipična frekvencija | Kontrole (primjeri) |
|------------|---------------------|---------------------|
| Politike | 12-24 mjeseca | A.5.1, A.5.10, A.5.15 |
| Obuke | 12 mjeseci | A.6.3 |
| Pregledi pristupa | 90 dana | A.5.18, A.8.2 |
| Firewall pravila | 6 mjeseci | A.8.20, A.8.22 |
| Backup testovi | 6 mjeseci | A.8.13 |
| Penetracijski testovi | 12 mjeseci | A.8.8 |
| Patch status | 30 dana | A.8.8 |
| Inventory pregledi | 6 mjeseci | A.5.9 |

## 6. Zaključak

Uspješna certifikacija prema ISO 27001:2022 zahtijeva ne samo implementaciju kontrola, već i sposobnost organizacije da dokumentira i prezentira dokaze o usklađenosti na sistematičan i efikasan način. Digitalni portal za upravljanje dokazima predstavlja ključni alat koji omogućuje organizacijama da:

- Centraliziraju i strukturiraju svoje dokaze
- Kontinuirano prate status usklađenosti
- Efikasno se pripreme za certifikacijske i nadzorne audite
- Smanje operativno opterećenje compliance tima
- Povećaju vjerojatnost uspješne certifikacije

Ovaj projekt ima za cilj razviti takav portal koji će biti praktičan, intuitivan i u potpunosti prilagođen zahtjevima ISO 27001:2022 standarda.