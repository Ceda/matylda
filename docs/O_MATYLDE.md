# O MATYLDĚ

## Co je Matylda?

**MATYLDA** je humanoidní open source robot z dílny OpenTechLab Jablonec nad Nisou, určený zejména k **edukativním, terapeutickým účelům nebo umění**.

Smyslem bylo stvořit **cenově dostupnou platformu**, vhodnou jako učební pomůcku pro kybernetiku, robotiku i programování.

### Autor
Autorem a konstruktérem je **Michal Seidl**. Pouze část designových prvků (tvar hlavy a rukou) byla převzata z open source projektu Poppy.

## Technické řešení

### Hardware - Kompletní seznam komponent

#### 3D tištěné díly
- **Tiskárna**: Minimální tisková plocha 200 x 250 x 199 mm
- **Soubory ke stažení**:
  - Matylda_white_parts.rar
  - Matylda_black_parts.rar
  - Matylda_electronic_parts.rar
  - Matylda_gadgets.rar

#### Elektronika a motory

**Servomotory:**
- 14 ks servomotor **MG995R** (nebo MG996R) s příslušenstvím
- 7 ks servomotor **MG90S** s příslušenstvím

**Řídící jednotky:**
- 3 ks **Arduino UNO R3** s příslušenstvím

**Displeje a indikátory:**
- 2 ks **LED matice 8×8** červené s MAX 7219

**Senzory:**
- 1 ks **ultrazvukový senzor** přiblížení 40 cm
- 1 ks **akcelerometr x,y,z s gyroskopem**
- 2 ks **zvukový senzor** s digitálním i analogovým výstupem
- 4 ks **fotorezistor**
- 1 ks **teplotní čidlo**

**Audio:**
- 1 ks **řečový modul** (10s záznamu)
- 1 ks **reproduktor** 1 W, 4 Ohm

**Elektronické komponenty:**
- 5 ks **rezistor 330Ω**
- 5 ks **rezistor 1kΩ**
- 2 ks **univerzální plošný spoj**
- Vodiče 0,5 mm tři barvy (červená, černá, modrá)
- Spínače a konektory

**Montážní materiál:**
- Šroubky (spojovací materiál)
- Stahovací pásky

#### Zapojení elektroniky

**⚠️ DŮLEŽITÉ BEZPEČNOSTNÍ UPOZORNĚNÍ:**
- Buď pečlivý při zapojování
- Vždy vše raději **dvakrát zkontroluj a proměř**, než zapojíš zdroj
- Schéma zapojení je dostupné na webu pro verzi s MP3 řečovým modulem

**Schéma zapojení:**
- Dostupné na: [robot-matylda.webnode.cz/zapojeni-matyldy](https://robot-matylda.webnode.cz/zapojeni-matyldy/)
- Schéma si můžeš uložit kliknutím pravého tlačítka myši a výběrem "uložit obrázek jako"
- Při maximálním přiblížení je vše dobře čitelné

**Základní konfigurace:**
- 3× Arduino UNO R3 propojené jako řídící jednotky
- Distribuce servo ovladačů mezi Arduina
- Zapojení senzorů (ultrazvuk, akcelerometr, gyroskop, zvukové, foto)
- Připojení LED matic 8×8 s MAX 7219
- Napájení servomotorů a řídících jednotek
- Zapojení řečového modulu a reproduktoru

### Možnosti rozšíření
Platformu lze snadno upgradovat:
- **Mikropočítač** (např. Raspberry Pi) - umožňuje:
  - Připojení k internetu
  - Spolupráci s volnými vývojářskými nástroji (Google talk)
  - Interaktivitu na úrovni vyspělých robotů
  - Rozhovor s člověkem
- **RFID čtečka** (cca 240 Kč) + náramky s RFID čipy (cca 65 Kč/ks)
- **GSM modul** - pro volání nebo zasílání e-mailů
- **Kamera** (560 Kč) - v čele má připraven otvor
- **Hlasové moduly** - pro přehrávání zvukových hlášek (až 10s záznamu na modul)

## Co vše lze Matyldu naučit?

Platforma v základní sestavě je schopna dosáhnout **plně autonomního chování**.

### 1. Samostatná chůze
- **Udržení rovnováhy**: Díky gyroskopu a akcelerometrům se Matylda učí držet rovnováhu i při vnějším silovém podnětu (šťouchnutí)
- **Vyhýbání překážkám**: Ultrazvukový senzor zajišťuje, že nikde nenarazí
- **Následování zvuku**: Dva analogové mikrofony umožňují určit směr zdroje zvuku - může "jít za zvukem"
- **Detekce světla/tmy**: Fotodioda umožňuje rozeznávat světlo a tmu, vyhýbat se tmavým místům nebo reagovat na změny osvětlení

### 2. Robotí budíček a rozcvička
- Nastavený čas probuzení
- Hlasové hlášky přes hlasový modul (např. "Vstávat a cvičit, lenochu")
- Reakce na hlasité podněty z mikrofonů
- Předcvičování podle naprogramované sekvence
- "Robotí Olga Šípková, křížená s Bobem a Bobkem" 😊

### 3. Hlídací pes
- **Detekce zvuku**: Mikrofony reagují na různou zvukovou intenzitu
- **Detekce světla**: Fotodioda reaguje na nečekané světlo, kdy by světlo být nemělo
- **Alarm**: Spuštění hlasového modulu (např. "Pomóc, zloději, chtějí mě ukradnout")
- **Notifikace**: S GSM modulem může vytočit telefonní číslo nebo zaslat e-mail

### 4. Rozpoznávání osob

#### Jednoduché řešení (pouze Arduino)
- **RFID čtečka** + náramky s RFID čipy
- Dosah: standardně do 5 cm, se zesilovačem až 1 m
- Akce: Personalizované pozdravy (např. "Ahoj Míšo, jsem ráda, že Tě vidím")

#### Pokročilé řešení (Arduino + Raspberry Pi)
- **Hlasové rozpoznávání**: Rozpoznávání osob na základě hlasu
- **Rozpoznávání obličeje**: S kamerou rozpoznává obličeje členů domácnosti
- **Umělá inteligence**: Využití volně dostupných nástrojů pro AI
- **Vyžaduje**: Připojení k internetu

## Filozofie projektu

> **Matylda rozhodně není hračka, i když si hraje ráda.**

- Je to **open source** projekt - lze ji rozšiřovat a upravovat dle libosti
- Je to **učební platforma** s širokou celosvětovou komunitou
- **Cenová dostupnost** je klíčovým principem
- Interaktivita umožňuje **částečné nebo zcela autonomní chování**

## Závěr

**Zkrátka Matylda se může naučit hodně a opravdu záleží jen na vás a vaší fantazii!**

Pokud máte větší fantazii, než jsou základní Matyldí schopnosti, nezapomeňte, že je open-source a lze ji rozšiřovat a upravovat dle vaší libosti.

---

## Kontakt

**Provozuje**: Platinum seven s.r.o.
**IČ**: 017 76 941
**Tel**: 704 324 446
**E-mail**: netron111@gmail.com
**Web**: https://robot-matylda.webnode.cz/
