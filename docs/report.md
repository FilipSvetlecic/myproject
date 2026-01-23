# Results - ISO 27001:2022 Evidence Portal

## 1. Implementirane funkcionalnosti

U okviru ovog projekta razvili smo web aplikaciju koja omogućuje organizacijama digitalno upravljanje dokazima (evidence) u skladu s ISO 27001:2022 standardom. Implementirane funkcionalnosti uključuju:

### 1.1 Katalog klauzula i kontrola
- Prikaz svih klauzula (4-10) i 93 kontrole iz Aneksa A u strukturiranom obliku
- Svaka klauzula i kontrola prikazana s ID-em, naslovom i kratkim sažetkom
- Pretraživanje i filtriranje po ID-u, naslovu ili tipu kontrole omogućuje jednostavno pronalaženje relevantnih zahtjeva

### 1.2 Upravljanje dokazima
- Omogućeno dodavanje i pohrana dokaza po kontroli:
  - Dokumenti (PDF, Word, izvještaji, politike)
  - Screenshotovi i fotografije (firewall dashboard, CCTV setup)
  - Konfiguracijski ispisi iz sustava
  - Linkovi na sustave (SIEM dashboard, ticketing sustav)
  - Kratke izjave ili napomene
- Pregled i organizacija dokaza po tipu i datumu

### 1.3 Sugestije i smjernice
- Za najčešće kontrole implementirani predlošci i primjeri dobrih dokaza:
  - **Firewalls** – primjer exporta pravila i screenshot blokiranog pokušaja
  - **CCTV** – screenshot postavke zadržavanja i primjer dnevnika posjetitelja
  - **Mrežna segmentacija** – VLAN dijagram i rezultati port-scan testiranja
  - **PAM (Privileged Access Management)** – lista privilegiranih računa i screenshot rotacije lozinki

### 1.4 Praćenje pokrivenosti i svježine
- Implementiran dashboard s prikazom statusa dokaza po kontroli:
  - **Zelena (Green)** – validno
  - **Žuta (Amber)** – uskoro ističe
  - **Crvena (Red)** – isteklo ili nedostaje
- Zadane frekvencije ažuriranja dokaza uključuju:
  - Treninzi – 12 mjeseci
  - Revizija pristupa – 90 dana
  - Firewall pravila – 6 mjeseci

### 1.5 Generiranje auditor-ready paketa
- Omogućena selekcija klauzula i kontrola za izvoz
- Generiranje ZIP paketa uključuje:
  - Sve odabrane dokaze
  - **manifest.json** s metapodacima (ID kontrole, tip dokaza)
  - **index.html** za pregled dokaza

## 2. Testni podaci
- Napravljen demo dataset s primjerima dokaza za minimalno 10 kontrola
- Testirani svi ključni scenariji: upload dokumenata, pregled statusa, predlošci za dokaze i izvoz auditor-ready paketa

## 3. Postignuti rezultati
- Web aplikacija je funkcionalna i spremna za internu upotrebu u organizacijama
- Omogućuje jednostavno praćenje i upravljanje dokazima, što olakšava pripremu za audit ISO 27001:2022
- Aplikacija demonstrira kako digitalizacija evidencije dokaza može ubrzati proces usklađenosti i smanjiti administrativni teret
