# Project Plan - ISO 27001:2022 Evidence Portal

## 1. Cilj projekta

Cilj ovog projekta je razviti web aplikaciju koja omogućuje organizacijama digitalno upravljanje dokazima (evidence) usklađenosti s ISO 27001:2022 standardom. Aplikacija omogućuje:

- Pregled i navigaciju kroz klauzule (4-10) i kontrole iz Aneksa A
- Dodavanje i pohranu dokaza za svaku klauzulu i kontrolu (dokumentacija, screenshotovi, konfiguracije, linkovi, izjave)
- Praćenje pokrivenosti i svježine dokaza
- Generiranje auditor-ready paketa za reviziju

## 2. Funkcionalnosti aplikacije

### 2.1 Katalog klauzula i kontrola
- Prikaz klauzula (4-10) i 93 kontrole iz Aneksa A u strukturiranom obliku
- Svaka klauzula i kontrola ima **ID, naslov i kratki sažetak**
- Mogućnost pretraživanja i filtriranja po ID-u, naslovu ili tipu kontrole

### 2.2 Upravljanje dokazima
- Omogućuje dodavanje dokaza po kontroli:
  - Dokumenti (PDF, Word, izvještaji, politike)
  - Screenshotovi i fotografije (firewall dashboard, CCTV setup)
  - Konfiguracijski ispisi (tekstualni export iz sustava)
  - Linkovi na sustave (SIEM dashboard, ticketing sustav)
  - Kratke izjave ili napomene
- Organizacija dokaza po tipu i datumu

### 2.3 Sugestije za dokaze
- Za najčešće kontrole prikaz predložaka i primjera dobrih dokaza:
  - **Firewalls** – export pravila, screenshot blokiranog pokušaja
  - **CCTV** – screenshot postavke zadržavanja, primjer dnevnika posjetitelja
  - **Mrežna segmentacija** – VLAN dijagram, rezultati port-scan testiranja
  - **PAM (Privileged Access Management)** – lista privilegiranih računa, screenshot rotacije lozinki

### 2.4 Praćenje pokrivenosti i svježine
- Prikaz statusa dokaza po kontroli:
  - **Zelena (Green)** – validno
  - **Žuta (Amber)** – uskoro ističe
  - **Crvena (Red)** – isteklo ili nedostaje
- Zadane frekvencije ažuriranja dokaza:
  - Treninzi – 12 mjeseci
  - Revizija pristupa – 90 dana
  - Firewall pravila – 6 mjeseci

### 2.5 Generiranje auditor-ready paketa
- Mogućnost selektiranja klauzula i kontrola za izvoz
- Generiranje ZIP paketa sadrži:
  - Sve odabrane dokaze
  - **manifest.json** (metadata: ID kontrole, tip dokaza)
  - **index.html** sa pregledom dokaza

## 3. Tehnička arhitektura

- **Frontend**: React.js / Vue.js ili sličan SPA framework
- **Backend**: Node.js / Django / Flask
- **Baza podataka**: PostgreSQL / SQLite
- **Pohrana dokumenata**: lokalno ili cloud storage (npr. AWS S3)
- **Autentikacija i autorizacija**: jednostavni korisnički računi za testiranje

## 4. Koraci razvoja

### 4.1 Faza 1 – Postavljanje okvira
- Implementirati strukturu klauzula i kontrola u bazi
- Prikaz kataloga klauzula i kontrola na web sučelju

### 4.2 Faza 2 – Upravljanje dokazima
- Omogućiti upload dokumenata, screenshotova i linkova
- Dodati pregled i pretraživanje dokaza po kontroli

### 4.3 Faza 3 – Sugestije i smjernice
- Implementirati predloške i primjere za često korištene kontrole

### 4.4 Faza 4 – Praćenje pokrivenosti i svježine
- Implementirati logiku za status dokaza (Green/Amber/Red)
- Automatsko računanje datuma isteka i upozorenja

### 4.5 Faza 5 – Generiranje paketa za reviziju
- Izrada funkcionalnosti selekcije klauzula i kontrola
- Generiranje ZIP paketa s manifestom i index.html

### 4.6 Faza 6 – Testiranje
- Testiranje s demo podacima za minimalno 10 kontrola
- Provjera svih funkcionalnosti: upload, status, sugestije i izvoz

## 5. Deliverables
- Funkcionalna web aplikacija sa:
  - Katalogom klauzula i kontrola
  - Uploadom i upravljanjem dokazima
  - Sugestijama po kontroli
  - Dashboardom za pokrivenost i svježinu
  - Izvozom auditor-ready paketa
- Demo dataset s primjerima dokaza za najmanje 10 kontrola
