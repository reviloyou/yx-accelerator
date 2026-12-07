# Byggeplan ringakselerator

Nov 23, 2026 · Oliver Villemann Bek

## Hvor du starter

Start hjemme med fase 0 og 1: sjekk delene, og få ESP32, skjermen og én IR-port til å virke på breadboardet. Ingenting av dette trenger mer enn USB-strøm, og det er grunnlaget for alt annet. Spolen og drivertrinnet kan du også lage hjemme, men første puls gjennom spolen tar du på skolen med labforsyning og oscilloskop.

Regelen er enkel: gå ikke videre før sjekkpunktet i fasen er bestått. En feil som blir funnet på breadboardet, tar minutter å rette. Den samme feilen loddet inn i et kort med 24 V kondensatorer tar en kveld.

| Fase | Hva | Hvor | Ferdig når |
| --- | --- | --- | --- |
| 0 | Inventar, verktøy, sikkerhet | Hjemme | Alle deler er telt og testet, det som mangler er skaffet |
| 1 | ESP32, skjerm, IR-porter og 74HC14 på breadboard | Hjemme | Kula gir nøyaktig én flanke per port, i riktig rekkefølge |
| 2 | Vikle og måle spolen | Hjemme | 120 vindinger, motstand rundt 0,4 til 0,5 Ω, ingen kortslutning mot noe |
| 3 | Drivertrinn med LED som last | Hjemme | LED følger GPIO25, blinker aldri ved oppstart, nødstoppen stopper den |
| 4 | Lodde perfboard og kraftblokk | Hjemme | Samme tester som fase 1 og 3 består på de loddede kortene |
| 5 | Prototypebanen, første skudd | Skolen | Farten ut er større enn farten inn, og drain holder seg under 100 V |
| 6 | Programmet, V0 til V8 | Hjemme og skolen | Løper parallelt med fase 1 til 5, se egen tabell |
| 7 | Ringen med 8 spoler | Hjemme og skolen | Kula går flere runder og farten øker for hver runde |
| 8 | Målinger og rapport | Skolen | Minst 10 kjøringer per innstilling, med fart per sektor |

Planen bygger videre på [Prototypeplan: ett spoletrinn](Prototypeplan.pdf) og [Slik henger akseleratoren sammen](Slik-henger-akseleratoren-sammen.pdf). Pinner og koblinger er de samme som der, og der står forklaringen på hvorfor kretsen ser slik ut.

## Fase 0: inventar, verktøy og sikkerhet

Tell og test delene før du lodder noe, og skaff det som mangler nå. Smådelene nederst i tabellen er ikke bestilt, men de trengs allerede i fase 1 og 3.

Figurene i denne planen bruker et vanlig breadboard med 830 hull og perfboardene dine på 60 x 80 mm, som har rundt 20 x 28 hull med 2,54 mm avstand. ESP32-kortet er LOLIN D32, som er 57 x 25,4 mm. Har du et annet breadboard, gjelder koblingene likevel, bare plasseringen blir en annen.

| Del | Prototype | Ring | Sjekk ved mottak |
| --- | --- | --- | --- |
| LOLIN D32 | 1 | 1 (samme) | Laster opp et testprogram, 3,3 V på 3V-pinnen |
| OLED 0,96 tommer, 128 x 64, I2C | 1 | 1 (samme) | Pinner GND, VDD, SCL, SDA. Svarer på adresse 0x3C med I2C-skanner |
| IR-LED 940 nm (klar) | 4 | 9 | Lyser lilla svakt sett gjennom mobilkameraet |
| IR-mottaker 940 nm (svart) | 4 | 9 | Spenningstesten i fase 1 |
| 74HC14, DIP-14 | 1 | 2 | Ingen bøyde bein |
| TC4427, DIP-8 | 1 | 4 | Ingen bøyde bein |
| IRFB4110 | 1 | 8 + reserve | Tekst på forsiden stemmer |
| UF5408 og 1.5KE36A | 1 av hver | 8 av hver | Stripen sitter i den ene enden |
| MBR20100CT | 1 | 1 |  |
| Kondensator 4 700 µF, 50 V | 2 | 2 eller flere, se fase 7 | Minusstripe, ingen bulk på toppen |
| Spolekropp, printet | 1 | 8 + 1 | Glir lett på slangen |
| Lakkert tråd 0,7 mm | 1 rull på 10 m | ca. 80 m til, se fase 7 | Mål lengden før du vikler |
| Stålkule 14 mm | 2 | 2 | Trekkes kraftig av en magnet |
| Nødstopp LA38-11ZS | 1 | 1 (samme) | NC leder når knappen er ute, NO leder når den er inne |
| Sikringsholder, 5 A sikring | 1 | 1 (samme) |  |
| 12 V-adapter, minst 1 A | 1 | 1 (samme) | 12 V på multimeteret |
| Motstander 100 Ω, 4,7 kΩ, 10 kΩ | 6, 1, 6 | 25, 1, 25 |  |
| **Bestilt, RS:** 100 nF keramisk | 3 | 8 |  |
| **Bestilt, RS:** 10 µF, minst 25 V | 1 | 4 |  |
| **Bestilt, RS:** IC-sokler DIP-8 og DIP-14 | 1 av hver | 4 og 2 |  |
| **Har:** hunnheader 1 x 16 til D32 | 2 | 2 (samme) | Hentet fra skolen. D32 har 16 pinner per side |
| **Valgfritt:** stiftlist følger skjermen, hunnheader 1 x 4 til den på perfboard | 1 pakke |  | Hent hunnheaderen sammen med D32-headerne fra skolen. Dupont-kabler har du |
| **Har:** tynn signalledning | ca. 10 m | ca. 20 m | 28 AWG i 5 farger holder til porter, skjerm, nødstopp og gateledninger |

Antall motstander er regnet slik: hver port bruker 100 Ω til LED-en og 10 kΩ opp til 3,3 V, og hver spolekanal bruker 2 x 100 Ω og 2 x 10 kΩ.

**Også verdt å ha, smådeler som ikke står i tabellen:**

- Skruterminaler 2-polet, 5,08 mm, 20 stk.: 12 V inn og 4 utganger på hvert driverkort.
- 1 kΩ, 2 stk.: i serie på GPIO14 i ringen.
- Rød LED og 10 kΩ: lyset som viser at kondensatorene er ladet.
- Zenerdiode 15 V (BZX85C15), 20 stk.: én fra gate til source på hver MOSFET.
- DC-kontakt med skrueklemmer: for 12 V-adapteren.
- 4,7 kΩ: utladningsmotstand og last i LED-testen i fase 3.
- Reservesikringer 5 A: har nok fra sikringsboksen.
- 100 kΩ og 10 kΩ, valgfritt: spenningsdeler for å måle kondensatorspenningen på GPIO39 i prototypen.

Vent med lakkert tråd til ringen, flere kondensatorer og mer 12 AWG til prototypen har vist om 120 vindinger og 2 kondensatorer holder. Av perfboard bruker du 4: kort A, portkortet og to driverkort.

**Fra macropad-settet kan du gjenbruke:**

- **0,96-tommers OLED (128 x 64):** dette er skjermen i planen. Den har plass til omtrent 8 korte linjer, dobbelt så mange som 0,91-tommeren fra macropaden, som blir reserve. Pinnene står i samme rekkefølge, GND, VDD, SCL, SDA, så koblingen i figurene gjelder. I koden settes høyden til 64 i stedet for 32. Du bruker én skjerm, med to sider du blar mellom med enkoderen: betjening (armert, puls, margin, spenning) og fysikk (fart, runde, sentripetalkraft, akselerasjon i g og kinetisk energi).
- **M3 x 16-skruer:** til å feste perfboardene på plata med printede avstandsstykker. De er trolig av stål, så hold dem minst 3 cm fra spolene.
- **EC11E-enkoder med trykknapp, med i ferdig utgave:** til å justere puls og margin og armere uten PC. Den trenger 3 pinner. I ringen bruker den GPIO5, 15 og 0, se pinnetabellen i fase 7.
- **MX-bryter, valgfritt:** som armeringsknapp på 1 pinne, hvis du ikke bruker enkoderen.

XIAO RP2040, 1N4148, SK6812 og tastehettene trengs ikke. 1N4148 tåler bare 0,2 A og kan ikke erstatte UF5408 over spolen.

**Verktøy:** loddebolt med fin spiss, loddetinn med flussmiddel, avbiter, avisoleringstang, multimeter, krympestrømpe og varmepistol eller lighter, tape og strips. Skolen har oscilloskop, 10x-probe og labforsyning.

**Sikkerhetsregler som gjelder i alle faser:**

- Vernebriller på alle kjøringer med spole. Kula kan sprette ut av en åpen slange.
- Kondensatorene kan holde 24 V og flere joule lenge etter at forsyningen er av. Mål spenningen over dem før du rører kretsen. Den 4,7 kΩ store utladningsmotstanden tømmer dem på rundt 4 minutter.
- Labforsyningen startes alltid på 0 V med strømgrense, og skrus sakte opp.
- Bare DC-utgangen på forsyningen.
- Ingen endringer i koblingen mens noe er på. Trekk USB og 12 V først.
- Få risikovurderingen godkjent av faglæreren før fase 5.

## Fase 1: signaldelen på breadboard

Målet er at en kule som ruller gjennom slangen gir nøyaktig én ren flanke på hver port, og at ESP32 lagrer tidene i riktig rekkefølge. Figur 1 nederst i fasen viser plasseringen på breadboardet.

**Om D32 på breadboardet:** Avstanden mellom pinnerekkene på D32 er så stor at kortet dekker nesten hele bredden. Står pinnene i rad b og i, har du bare ett ledig hull per pinne, i rad a og j. Det holder til én Dupont-ledning per pinne, og det er alt du trenger her.

1. **ESP32.** Installer Arduino-rammeverket via utvidelsen PlatformIO IDE i VS Code, og lag prosjektet slik fase 6 viser (kortet heter lolin\_d32). Last opp et program som skriver til serieporten, og åpne seriemonitoren i PlatformIO. Mål 3,3 V mellom 3V og GND.
2. **Skjermen.** VDD til 3V (VDD er pluss, på andre skjermer merket VCC), GND til GND, SDA til GPIO21 og SCL til GPIO22. Kjør en I2C-skanner, og vis en tekst. Ferdig når skjermen viser tall som endrer seg.
3. **Én IR-port, bare måling.** Sett LED-en og mottakeren i hullene i den rette prototypedelen, med slangen klikket på plass. LED: 3V, 100 Ω, LED-anode (langt bein), katode til GND. Mottaker: det ene beinet til GND, det andre til en node med 10 kΩ opp til 3V. Mål spenningen på noden.
   - Fri stråle: under 1 V. Kula eller en finger i strålen: over 2,5 V.
   - Nesten ingen endring: snu mottakeren. Fortsatt liten endring: den er trolig en fotodiode, så bytt 10 kΩ med 47 eller 100 kΩ og mål på nytt.
4. **74HC14.** Pinne 14 til 3V og pinne 7 til GND, med 100 nF rett mellom dem. Noden fra porten går til inngang 1, og utgang 2 går til GPIO32. Koble alle ubrukte innganger til GND, ellers kan brikken svinge og bli varm.
5. **Testprogram (V2).** Avbrudd på fallende flanke, tiden lagres med `micros()` og skrives til serieporten. Rull kula gjennom: én linje per passering.
6. **Resten av portene.** Lag G2, G3 og G4 likt, og koble dem etter tabellen. Rull kula gjennom hele delen og sjekk at rekkefølgen alltid er G1, G2, G3, G4.

| Port | Plass fra spolemidte | 74HC14 inn / ut | ESP32 |
| --- | --- | --- | --- |
| G1 | -80 mm | 1 / 2 | GPIO32 |
| G2 | -30 mm | 3 / 4 | GPIO33 |
| G3 | +40 mm | 5 / 6 | GPIO34 |
| G4 | +90 mm | 9 / 8 | GPIO36 (VP) |

Ubrukte innganger 11 og 13 kobles til GND. GPIO34 og 36 har ingen intern pull-up, men det trengs ikke, fordi 74HC14 driver dem. Bruk ikke GPIO35, for på D32 sitter den på batterimålingen.

**Sjekkpunkt:** Ti passeringer gir ti linjer per port, alltid i riktig rekkefølge, og ingen ekstra flanker når kula ligger stille i strålen. Får du doble flanker, er porten for lysutsatt: dekk den med svart tape.

![Figur 1: signaldelen på breadboard](../Medialibrary/Byggeplan/fig1_breadboard_signal.png)

## Fase 2: vikle og måle spolen

Spolen er 120 vindinger med 0,7 mm tråd på spolekroppen på 23,2 mm, og den bruker rundt 9,5 m tråd. Én rull på 10 m holder så vidt, så mål rullen før du begynner.

Viklelengden er 19,2 mm, og det gir omtrent 25 vindinger per lag og 5 lag. Det ytterste laget blir rundt 29 mm i diameter, under flensen på 32 mm.

1. Tre spolekroppen på en bit av slangen med en rundstokk eller et bor inni, så den holder formen mens du vikler.
2. La 10 cm tråd stikke ut gjennom sporet i den ene flensen. Fest den med tape.
3. Vikle tett og jevnt, vinding ved vinding. Tell hvert lag, og skriv ned antallet. Hold tråden stram, men ikke så hardt at lakken skrapes.
4. Stopp på 120, og før enden ut gjennom det andre sporet. Fest siste lag med tape eller en dråpe sekundlim.
5. Skrap lakken av den ytterste centimeteren på begge ender med kniv eller sandpapir til kobberet er blankt, og fortinn endene.
6. Mål motstanden. Hold multimeterpinnene mot hverandre først, og trekk den verdien fra.

**Forventet:** rundt 0,4 til 0,5 Ω. Har skolen LCR-måler, mål også induktansen. Med 120 vindinger blir den trolig rundt 0,3 mH, men det er et overslag. Skriv ned målte verdier, for de trengs i rapporten.

**Sjekkpunkt:** Motstanden er i området over. Mellom tråden og alt annet av metall er det ingen kontakt. Spolekroppen glir fortsatt på slangen og passer i luka i den rette prototypedelen.

Vikle bare én spole nå. Det er først etter fase 5 du vet om antall vindinger er riktig.

## Fase 3: drivertrinnet med LED som last

Her tester du hele styrekjeden fra GPIO25 til MOSFET-en, men med en LED og 4,7 kΩ i stedet for spolen. Det eneste som har spenning, er 12 V-adapteren, så en feil koster ingenting. Figur 2 viser oppsettet.

| Fra | Til | Merknad |
| --- | --- | --- |
| 12 V-adapter + | Nødstopp NC | NC er lukket når knappen er ute |
| Nødstopp NC | TC4427 pinne 6 (VDD) | 100 nF og 10 µF fra pinne 6 til pinne 3, tett inntil brikken |
| 12 V-adapter - | TC4427 pinne 3 (GND) | Dette er også felles minus |
| D32 GND | Felles minus | Uten denne virker ingenting |
| GPIO25 | 100 Ω, så TC4427 pinne 2 (IN A) | 10 kΩ fra pinne 2 til GND |
| TC4427 pinne 4 (IN B) | GND | Ubrukt kanal |
| TC4427 pinne 7 (OUT A) | 100 Ω, så gate på IRFB4110 | 10 kΩ fra gate til source |
| IRFB4110 source | Felles minus |  |
| +12 V etter nødstoppen | 4,7 kΩ, LED, IRFB4110 drain | LED-ens lange bein mot 4,7 kΩ |
| Nødstopp NO | GPIO27 og GND | Intern pull-up i programmet |

TC4427 er ikke-inverterende: høy inngang gir 12 V ut. IRFB4110 med teksten mot deg har gate til venstre, drain i midten og source til høyre. Tappen er koblet til drain.

1. Sett inn TC4427 og MOSFET-en på samme breadboard som i fase 1, men med 12 V på en egen skinne. **Bland aldri 12 V-skinnen med 3,3 V-skinnen.**
2. Last opp et program som setter GPIO25 lav i `setup()`, venter 3 s og blinker 1 s på, 1 s av.
3. Mål gate mot source: 0 V og 12 V i takt med blinkingen. LED-en skal følge.
4. Trykk resetknappen og trekk USB flere ganger. LED-en skal aldri blinke under oppstart.
5. Trykk inn nødstoppen: LED-en slukker selv om GPIO25 er høy, og programmet skal se at GPIO27 går lav.
6. Bytt til korte pulser på 500 µs. LED-en blinker svakt. På skolen kan du se pulsen på oscilloskopet.

**Sjekkpunkt:** Alle seks punktene består. Det er dette trinnet som hindrer at spolen står på for lenge senere, så ikke hopp over det.

![Figur 2: drivertrinnet med LED som last](../Medialibrary/Byggeplan/fig2_breadboard_driver.png)

## Fase 4: perfboard og kraftblokk

Når breadboardet virker, flytter du kretsen over på to perfboard og én frittkoblet kraftblokk. Delingen er bevisst: 3,3 V og 12 V er aldri på samme kort, og de store strømmene går aldri gjennom kortbanene.

| Del | Hva den har | Brukes i ringen | Figur |
| --- | --- | --- | --- |
| Kort A, styrekort | D32 i hunnheadere, 74HC14, motstander og kontakter til 4 porter, skjerm, nødstopp og driverkort | Ja, sammen med et ekstra portkort for port 5 til 9 | 3 |
| Kort B, driverkort | To sokler for TC4427, 4 kanaler med inngangsmotstand og pull-down, 12 V inn | Ja, du lager ett til, slik at du får 8 kanaler | 4 |
| Kraftblokk | Kontakter, sikring, Schottky, kondensatorer, spole, vern og MOSFET, koblet med 12 AWG | Kondensatorene og inngangen deles, hver spole får egen MOSFET og eget vern | 5 |

Figurene er forslag til plassering sett fra komponentsiden. Det er koblingstabellene i fase 1 og 3 som gjelder. Pinnene på D32 er merket på kortet, så lodd hver ledning til pinnen med riktig merke, ikke etter plassering i figuren.

**Hvorfor gatemotstanden sitter på MOSFET-en:** 100 Ω og 10 kΩ mellom gate og source loddes rett på beina til MOSFET-en. Da holdes gaten lav selv om ledningen fra driverkortet løsner, og ringing i ledningen dempes der den oppstår. Ledningen fra driverkortet er et tvunnet par, utgang og source, under 15 cm. På de samme beina sitter også en zenerdiode på 15 V (BZX85C15) fra gate til source, med stripen mot gate. Den kapper topper som kobles over fra drain, siden gaten bare tåler rundt 20 V.

![Figur 3: kort A, styrekort](../Medialibrary/Byggeplan/fig3_kort_A.png)

![Figur 4: kort B, driverkort](../Medialibrary/Byggeplan/fig4_kort_B.png)

![Figur 5: kraftblokka](../Medialibrary/Byggeplan/fig5_kraftblokk.png)

### Loddeplan

Lodd i denne rekkefølgen, og test etter hvert trinn. Brikkene settes først i soklene etter at spenningen er målt.

- [ ] Kort A: GND-skinner, 3,3 V-skinne og hunnheaderne til D32. Sett i D32, koble USB og mål 3,3 V på skinnen. Ingen kortslutning mellom 3,3 V og GND.
- [ ] Kort A: sokkel til 74HC14, 100 nF og ledningene for ubrukte innganger. Mål 3,3 V mellom pinne 14 og 7 uten brikke, sett så i brikken.
- [ ] Kort A: én port med 100 Ω, 10 kΩ og stiftlist. Test som i fase 1, og lag så de tre andre.
- [ ] Kort A: stiftlister til skjerm, nødstopp og driverkort. Kjør V2-programmet med kula.
- [ ] Kort B: sokler, 100 nF og 10 µF per brikke og skruterminalen for 12 V. Mål 12 V mellom pinne 6 og 3 uten brikke.
- [ ] Kort B: inngangsmotstander og pull-down. Sett i TC4427, og gjenta LED-testen fra fase 3 med kortene.
- [ ] Kraftblokk: lodd den sist, se figur 5. Sjekk polaritet på kondensatorer, UF5408, 1.5KE36A og MBR20100CT før første spenning.
- [ ] Mål med multimeter at C+ og C- ikke er kortsluttet, og at tappen på MOSFET-en ikke berører noe annet.
- [ ] Krympestrømpe på alle skjøter i kraftblokka, og strips på ledningene.

**Felles minus:** Trekk en egen tynn ledning fra source på MOSFET-en til GND på kort A og kort B. Den skal ikke gå via 12 AWG-ledningen. Oscilloskopets jordklemme settes også her.

## Fase 5: prototypebanen og første skudd

Prototypen er den rette delen på 210 mm med én spole og fire porter. Målet er å vise at farten ut er større enn farten inn, og å finne riktig timing før du bygger åtte spoler.

### Montering

1. Tre spolekroppen på slangen, og klikk slangen ned i sporet slik at spolen havner i luka.
2. Sett LED-ene på den ene siden og mottakerne på den andre i alle fire portene. Dekk portene med svart tape.
3. La slangen fortsette rundt 30 cm før G1 som rampe, og legg starten høyere med en fast stopper for kula. Da får kula samme startfart hver gang.
4. La slangen fortsette etter G4 inn i en fangboks med noe mykt i.
5. Fest delen til et bord eller en plate med to skruer, slik at den ikke flytter seg mellom kjøringene.

Startfarten fra rampen kan du regne ut som kontroll. For en kule som ruller uten å gli, er farten etter høydeforskjellen h:

```latex
v = \sqrt{\tfrac{10}{7}\, g h}
```

Med h = 5 cm gir det omtrent 0,84 m/s. Den målte farten fra G1 til G2 blir litt lavere på grunn av friksjon, og forskjellen er et fint punkt i rapporten.

### Første kjøring på skolen

Oppsett: labforsyningen på DC, 0 V og strømgrense 1 A. Kanal 1 på oscilloskopet måler gate, kanal 2 måler drain med 10x-probe. Begge jordklemmene på source.

1. **Uten kule, 6 V.** Send én puls på 500 µs med kommando. Gate skal vise en firkant fra 0 til 12 V. Drain faller mot 0 V under pulsen og får en topp når den slutter.
2. **Sjekk toppen på drain.** Den skal ligge godt under 100 V. Toppen er forsyningsspenningen pluss rundt 40 til 50 V fra TVS-dioden: omtrent 45 til 55 V ved 6 V, og opp mot 75 V ved 24 V.
3. **Med kule, 6 V.** Slå på automatisk timing med margin 5 mm. Kjør 10 ganger og sjekk at farten ut er større enn farten inn.
4. **Øk spenningen i trinn på 3 V** opp til 24 V. Kjør 10 ganger per trinn, og lagre CSV-filen.
5. **Etter hvert trinn:** slå av, vent til kondensatorene er under 2 V, og kjenn på spolen og MOSFET-en.

Hev strømgrensen til 3 A, og senere til 6 A, hvis forsyningen går i strømbegrensning mellom kjøringene.

**Stopp og finn årsaken hvis:**

- toppen på drain går over 90 V
- farten ut er lavere enn farten inn, som betyr at spolen står på for lenge og bremser kula
- spolen blir for varm til å holde på, over rundt 50 °C
- sikringen går

**Sjekkpunkt:** Ved 24 V gir 10 kjøringer på rad større fart ut enn inn, med lite spredning. Mål også hvor mye spenningen over kondensatorene faller under én puls. Det tallet bestemmer om ringen trenger flere kondensatorer.

**Finn beste timing:** Kjør samme spenning med margin 2, 5, 8 og 12 mm. Margin er hvor lang tid før spolemidten pulsen slutter. Den marginen som gir størst økning i fart, bruker du i ringen.

## Fase 6: programmet i trinn

Programmet bygges i små versjoner som hver har sin test, og versjonene følger fasene i byggingen. Lagre hver versjon som består, så du alltid kan gå tilbake.

| Versjon | Innhold | Fase | Består når |
| --- | --- | --- | --- |
| V0 | Pinner, serieport, GPIO25 lav først i `setup()` | 1 | Serieporten skriver, testutgangen er lav ved oppstart og reset |
| V1 | Skjerm via I2C | 1 | Skjermen viser tekst og tall |
| V2 | Avbrudd på portene med `micros()` | 1 | Én linje per port per passering, riktig rekkefølge |
| V3 | Fart inn og ut, CSV over USB | 1 | Farten stemmer med en slow motion-video |
| V4 | Armering og fast puls | 3 | Bare én puls per passering, og bare når systemet er armert |
| V5 | Timing ut fra målt fart | 3 | Pulsen slutter riktig antall mm før spolemidten, sjekket med LED og oscilloskop |
| V6 | Nødstopp, tidsgrenser og feiltilstand | 3 | Alle sikkerhetsreglene under er testet |
| V7 | Kommandoer og måleserier fra PC | 3 | Du kan endre puls og margin og kjøre 10 kjøringer |
| V8 | Spole på skolen | 5 | Lav spenning først, så økning når signalene ser riktige ut |
| V9 | Ring: 9 porter og 8 kanaler, neste spole følger rekkefølgen | 7 | LED på hver kanal tenner i riktig rekkefølge når kula skyves rundt for hånd |
| V10 | Ring: fart per sektor, rundetid og rundenummer i CSV | 7 | 8 farter per runde, og rundetiden stemmer med summen |
| V11 | Ring: målfart og utrulling | 8 | Spolene slås av ved valgt fart, og kula ruller ut mens tidene logges |

### Oppsett i VS Code og PlatformIO

All koden skrives i VS Code med utvidelsen PlatformIO IDE, og med Arduino-rammeverket. Koden er den samme som i Arduino IDE, så eksempler du finner på nettet virker, men PlatformIO holder styr på biblioteker, filer og versjoner for deg.

1. Installer VS Code, og søk etter **PlatformIO IDE** under utvidelser. Start VS Code på nytt når den er installert.
2. Trykk på maur-ikonet til PlatformIO, velg **New Project**, gi det navnet `akselerator`, velg kortet **WEMOS LOLIN D32** og rammeverket **Arduino**.
3. Bytt innholdet i `platformio.ini` med dette:

```ini
[env:lolin_d32]
platform = espressif32
board = lolin_d32
framework = arduino
monitor_speed = 115200
monitor_eol = LF
monitor_echo = yes
monitor_filters = log2file
lib_deps =
    adafruit/Adafruit SSD1306
    adafruit/Adafruit GFX Library
    madhephaestus/ESP32Encoder
```

4. Koble til D32 med USB. Kommer det ingen COM-port, mangler trolig driveren til USB-brikken på kortet (CH340). Installer den og prøv igjen.
5. Bruk knappene nederst i VS Code: hake bygger, pil laster opp, støpselet åpner seriemonitoren.

**Hva innstillingene gjør:** `monitor_eol` og `monitor_echo` gjør at kommandoene `a`, `d` og `p500` kommer riktig fram og vises når du skriver dem. `log2file` lagrer alt fra seriemonitoren i en loggfil i prosjektmappa, så hver måleserie havner på disk uten kopiering. `lib_deps` henter bibliotekene til skjermen og enkoderen automatisk.

**Filene i prosjektet:**

| Fil | Innhold |
| --- | --- |
| `src/main.cpp` | `setup()` og hovedløkka, lite annet |
| `src/pinner.h` | Alle pinnenumre og konstanter samlet, som r = 0,251 m og sektorlengden |
| `src/porter.cpp` | Avbrudd fra IR-portene og lagring av tider |
| `src/puls.cpp` | Timeren, spoleutgangene og sikkerhetsgrensene |
| `src/skjerm.cpp` | Skjermen og enkoderen |
| `src/kommandoer.cpp` | Kommandoer fra PC og CSV ut |

Små testprogrammer, som I2C-skanneren og LED-blinken i fase 3, lager du som egne PlatformIO-prosjekter i en mappe `tester/`, så de ikke blandes med hovedprogrammet.

**Versjoner:** Lag et git-lager for prosjektet med kildekontroll-panelet i VS Code. Gjør en commit hver gang en versjon består testen sin, og merk den V0, V1 og så videre. Da kan du alltid gå tilbake til siste versjon som virket, og du har et godt grunnlag for rapporten.

### Slik er programmet bygd opp

- **Avbrudd:** hver port har sitt eget avbrudd som bare lagrer tiden og portnummeret. All regning skjer utenfor avbruddet.
- **Pulsen:** start og stopp styres av en maskinvaretimer (`esp_timer` med engangstid), ikke av `delay()`. Da kommer pulsen til riktig tid selv om skjermen oppdateres.
- **Hovedløkka:** gjør bare styringen og kjører på kjerne 1. Skjerm, enkoder, kommandoer og CSV kjører i en egen oppgave på kjerne 0, fordi en full oppdatering av skjermen tar rundt 25 ms og ellers kunne forsinket en puls.

### Slik programmerer du hver del

Bygg delene i rekkefølgen under, og skriv koden selv. For hver del står jobben, hva den får inn og gir ut, hvilke verktøy du trenger, hva du må passe på og hvordan du tester. Versjonene V0 til V11 i tabellen over er sjekkpunktene.

**Dataflyten:** IR-port → avbrudd lagrer tiden → styringen regner fart og planlegger puls → timer slår spolen på og av → målingen går til skjerm og CSV.

#### 1. pinner.h: alle tall på ett sted

- **Jobb:** samle pinnenumre og konstanter, så et tall aldri står to steder i koden.
- **Inn:** pinnetabellene i fase 1 og 7, og målene 0,1971 m mellom portene, 0,030 m fra port til spolemidte, r = 0,251 m og maks puls 3000 µs.
- **Bruk:** `constexpr` for alle konstanter.
- **Pass på:** skriv én spolepinne per linje, så du ser at ingen av dem er 0, 5, 14 eller 15.

#### 2. main.cpp: oppstart i riktig rekkefølge

- **Jobb:** starte alt i en trygg rekkefølge og kjøre styringen.
- **Rekkefølge i `setup()`:** alle spoleutganger som OUTPUT og LOW helt først, så Serial, så nødstoppen som INPUT\_PULLUP, så portene som INPUT, så oppgaven for skjerm og kommandoer, og til slutt tilstanden «ikke armert».
- **Pass på:** `loop()` kjører på kjerne 1 og skal aldri vente. Ingen `delay()`, ingen skjerm og ingen lange utskrifter der.
- **Test (V0):** en LED på en spoleutgang blinker aldri ved oppstart eller reset.

#### 3. porter.cpp: tiden for hver passering

- **Jobb:** lagre når kula bryter hver port.
- **Inn:** fallende flanke fra 74HC14. **Ut:** en kø med portnummer og tid i µs.
- **Bruk:** `attachInterrupt` med FALLING, én funksjon per port. Funksjonene merkes `IRAM_ATTR`, og variabler som deles med resten av koden merkes `volatile`.
- **I avbruddet:** les `micros()`, legg tid og port i en ringbuffer, og avslutt. Ingen Serial, ingen desimaltall og ingen skjerm.
- **Utenfor avbruddet:** hent hendelsene, sjekk at porten er den du venter, og regn Δt med `uint32_t`-subtraksjon. Da blir svaret riktig også når `micros()` går rundt etter 71 minutter.
- **Pass på:** ignorer en ny flanke på samme port innen 2 ms, og forkast farter under 0,1 eller over 25 m/s. Det er støy.
- **Test (V2):** rull kula sakte og raskt. Én linje per port, i riktig rekkefølge.

#### 4. puls.cpp: når spolen skal være på

- **Jobb:** regne ut og gjennomføre pulsen for hver spole.
- **Inn:** tiden kula passerte porten foran spolen, og farten fra forrige sektor (i prototypen fra G1 til G2). **Ut:** én puls på riktig GPIO.
- **Regning:** tilgjengelig tid = (0,030 m − margin) / v. Er den lengre enn maks puls, venter du differansen før start. Ellers starter du med en gang og kutter ved tilgjengelig tid.
- **Bruk:** to engangstimere fra `esp_timer`, én som slår spolen på og én som slår den av. Lag dem én gang i oppstarten med `esp_timer_create`, og start dem med `esp_timer_start_once`.
- **Tilstander per spole:** klar, venter, på, hviler. En ny puls tillates først etter hviletiden, 100 ms i prototypen.
- **Sikkerhet:** én funksjon `alleAv()` som setter alle utganger lave og avarmerer. Den kalles av nødstoppen, ved feil og av en vakt i `loop()` som slår alt av hvis en utgang har vært på lenger enn maks puls pluss 0,5 ms.
- **Test (V4 til V6):** LED og oscilloskop. Sammenlign start og lengde med det du regner ut for hånd.

#### 5. skjerm.cpp: skjerm og enkoder på kjerne 0

- **Jobb:** vise tall og ta imot innstillinger uten å forstyrre styringen.
- **Bruk:** en egen FreeRTOS-oppgave med `xTaskCreatePinnedToCore` på kjerne 0, som oppdaterer skjermen 5 ganger i sekundet.
- **Skjerm:** `Adafruit_SSD1306` med 128 x 64 og adresse 0x3C. Sett I2C til 400 kHz med `Wire.setClock`, ellers tar én oppdatering nesten 0,1 s.
- **Enkoder:** `ESP32Encoder`, i ringen på GPIO5 og 15. Vri for å endre verdi eller bla side, trykk for å velge eller armere. Knappen trenger avprelling på rundt 30 ms.
- **Data fra styringen:** kopier tallene inn i en felles struct beskyttet med en mutex, eller send dem i en FreeRTOS-kø. Skjermen leser bare, og endrer aldri styringen direkte.
- **Test (V1 og V7):** tallene oppdateres mens kula går, og pulsene er like presise som uten skjerm.

#### 6. kommandoer.cpp: PC og CSV

- **Jobb:** ta imot kommandoer og sende måledata.
- **Bruk:** les en hel linje fra Serial, se på første tegn (a, d, p, m, s) og tallet etter.
- **Ut:** én CSV-linje per måling, med en overskriftslinje ved oppstart. `log2file` i PlatformIO lagrer dem.
- **Pass på:** denne delen kjører også på kjerne 0, så en treg PC aldri bremser en puls.
- **Test (V3 og V7):** send `p500`, og se at neste CSV-linje viser den nye pulsen.

**Når noe ikke virker:** test én del om gangen med utskrifter til Serial, og fjern dem fra avbrudd og styring igjen når delen virker.

### Sikkerhetsregler i koden

- Alle spoleutganger settes lave først i `setup()`, og etter reset er systemet ikke armert.
- Pulsen er aldri lenger enn 3 ms. Hovedløkka slår i tillegg av en utgang som har stått på for lenge.
- Ingen puls uten gyldig fart. I prototypen kommer farten fra G1 og G2, i ringen fra forrige sektor.
- Minst 100 ms mellom pulser i prototypen. I ringen gjelder det per spole.
- Utløses ingen port innen 1 s, slås alt av og systemet avarmeres.
- Nødstoppen (GPIO27) gir straks lave utganger og avarmering, i tillegg til at den bryter 12 V til driverne.

### Kommandoer og data

- Kommandoer: `a` armer, `d` avarmerer, `p500` setter maks puls i µs, `m5` setter margin i mm, `s` viser status.
- CSV i prototypen: `kjoring, U_V, v_inn_mps, v_ut_mps, puls_us, margin_mm, tid_ms`.
- CSV i ringen: `runde, sektor, t_us, dt_us, v_mps, U_V`, én linje per port.
- Spenningen skrives inn for hver serie, siden forsyningen stilles for hånd.

## Fase 7: ringen

Ringen er prototypen ganget med åtte: hver spole har sin port 30 mm før spolemidten, som G2 i prototypen. Derfor kan timingen og marginen du fant i fase 5 brukes direkte. Begynn først på ringen når sjekkpunktet i fase 5 er bestått.

### Kjøp før ringen

- **Tråd:** åtte spoler trenger rundt 80 m. En rull på 10 m holder bare så vidt til én spole, så en rull på 500 g (rundt 140 m) er tryggere.
- **12 AWG:** hver spole får et par ledninger ut fra midten, rundt 0,3 m hver vei. Det blir rundt 5 m av hver farge i tillegg til det prototypen brukte.
- **Kondensatorer:** se på spenningsfallet du målte i fase 5. Faller spenningen mer enn rundt 15 % per puls, bør ringen ha 4 til 6 kondensatorer i stedet for 2.
- **Perfboard:** ett ekstra driverkort og ett portkort for port 5 til 9.

### Plassering på plata

All kraftelektronikk står i midten: kondensatorer, Schottky, de åtte MOSFET-ene og vernet til hver spole. Spolene selv er passive, og hver får et tvunnet par i 12 AWG ut til seg, C+ og drain. Kort A, portkortet og de to driverkortene står i mellomrommene mellom spoleledningene. Der en signalledning må krysse en 12 AWG-ledning, krysser den i rett vinkel. Hjørnene får kontakter og sikring, nødstopp, 12 V inn og skjerm, som på tegningen [`plassering_plate.pdf`](../3D%20prints/plassering_plate.pdf). Figur 6 viser oppsettet.

Hver MOSFET har sin egen UF5408 og 1.5KE36A over sin spole, loddet ved MOSFET-en. Tappene er drain, så MOSFET-ene kan ikke stå på samme kjøleplate. Pulsene er korte, så de trenger ingen kjøling, men stå ikke tettere enn at tappene ikke kan berøre hverandre.

![Figur 6: ringen sett ovenfra](../Medialibrary/Byggeplan/fig6_ring_oppsett.png)

### Pinner i ringen

| Funksjon | Pinne | Merknad |
| --- | --- | --- |
| Måleport, 80 mm før S1 | GPIO32 |  |
| Port P1 til P4 | GPIO33, 34, 36, 39 | 34, 36 og 39 er bare innganger, og det passer her |
| Port P5 til P8 | GPIO18, 19, 23, 14 | 14 kobles via 1 kΩ i serie, fordi den kan gi pulser mens ESP32 starter. GPIO35 er ikke ute på kanten av D32 |
| Spole S1 til S4 | GPIO25, 26, 13, 4 |  |
| Spole S5 til S8 | GPIO16, 17, 2, 12 | 2 og 12 må være lave ved oppstart, og det sørger pull-down på driverkortet for |
| Nødstopp | GPIO27 |  |
| Skjerm | GPIO21 og 22 |  |

Ikke bruk GPIO0, 5, 14 eller 15 til spoler. De kan gi pulser eller stå høye mens ESP32 starter, og da kunne en spole slått seg på. GPIO16 og 17 finnes på D32-en din.

**Enkoderen i ferdig utgave:** A og B på GPIO5 og 15, trykknappen på GPIO0, alle med intern pull-up og felles pinne til GND. GPIO0 er oppstartspinnen, så ikke hold knappen inne mens ESP32 starter. GPIO5 har den blå LED-en på D32, så den blinker når du vrir. Det er ufarlig.

### Byggerekkefølge

- [ ] Vikle 8 spoler, og mål motstanden. De bør ligge innen omtrent 10 % av hverandre.
- [ ] Gjør rettelsene fra `LES_MEG.txt` på segmentene fra versjon 1: testet: LED går helt inn i alle indre hull, også i målesegmentet, så ingen boring trengs.
- [ ] Tre spolekroppene på slangen, sett sammen segmentene med 24 filamentpinner, og skru ringen fast. Sjekk 29 mm fra kanten på alle fire sider.
- [ ] Klipp slangen til rundt 1 572 mm, og legg skjøten ved S7 der kula legges inn.
- [ ] Monter 9 porter: LED på utsiden, mottaker på innsiden, ledningene inn mot midten. Test alle med V2 ved å skyve kula rundt.
- [ ] Koble driverkortene, og test hver kanal med LED som last, som i fase 3. Med V9 skal LED-ene tenne i riktig rekkefølge når kula skyves rundt.
- [ ] Lodd kraftbrettet i midten, og koble spolene. Sjekk polaritet og kortslutning som i fase 4.
- [ ] På skolen, 6 V: én puls per kanal uten kule, og se på drain for hver av dem.
- [ ] 12 V med kule: legg kula like før P1, og gi en startpuls på S1. Deretter tar timingen over.
- [ ] Øk spenningen i trinn på 3 V, og følg med på temperaturen i spolene. Akseptabelt er det du kan holde på uten problem.

**Sjekkpunkt:** Kula går minst 10 runder, og farten øker de første rundene til den flater ut. Den farten den flater ut på, er der energien fra spolene er like stor som det friksjonen tar.

### Ferdig utgave: boks og betjeningspanel

Når ringen virker, flyttes elektronikken inn i en printet boks i midten av ringen, med et hevet panel for skjermen og enkoderen. Boksen må passe innenfor rundt 300 x 300 mm, der kortene står i figur 6.

- **Inni boksen:** kraftbrettet, de 8 MOSFET-ene, kort A, portkortet og de to driverkortene. Hold kraftdelen og signaldelen på hver sin side av boksen.
- **Hevet panel:** skjermen i en hunnheader og enkoderen, vinklet mot den som står ved bordet. Bruk korte ledninger ned til kort A.
- **Utenpå, ikke inni:** nødstoppen, 4 mm-kontaktene og sikringen. Nødstoppen skal nås uten å lete, og sikringen skal kunne byttes uten å åpne boksen.
- **Lys for ladede kondensatorer:** en rød LED med 10 kΩ mellom C+ og C-, synlig utenpå. Den lyser så lenge det er spenning igjen, og forteller at boksen ikke skal åpnes ennå.
- **Lokk som kan tas av:** med skruer, så du kommer til for måling og feilsøking. Bruk messing eller rustfrie skruer, eller hold stålskruer minst 3 cm fra spolene.
- **Ledninger ut:** 8 tvunnede par til spolene og 9 portledninger, gjennom egne hull. Merk hver ledning med spole- eller portnummer.

Enkoderen erstatter ikke nødstoppen. Den armerer og justerer, men det er nødstoppen som bryter 12 V til driverne.

## Fase 8: målinger og beregninger til Fysikk 2

Hvert tall i rapporten skal komme fra minst 10 kjøringer, med gjennomsnitt og spredning. Under står hvilke målinger du tar og hva du regner ut fra dem.

| Måling | Hvor | Du regner ut |
| --- | --- | --- |
| Fart inn og ut ved 6 til 24 V | Prototypen | Δv per puls som funksjon av spenningen |
| Fart inn og ut ved ulik margin | Prototypen | Beste timing, og at spolen bremser hvis den står på forbi midten |
| Spenningsfall over kondensatorene | Prototypen, oscilloskop | Energien spolen tar per puls, og virkningsgraden |
| Fart per sektor, runde for runde | Ringen | Farten mot rundenummer, sentripetalakselerasjon og baneakselerasjon |
| Utrulling uten spoler | Ringen | Friksjonen, ut fra hvor fort farten faller |

### Formlene

Kula har masse rundt 11,2 g, og senteret går på r = 0,251 m. Avstanden mellom to porter langs banen er 0,1971 m.

Fart i én sektor og over en hel runde:

```latex
v = \frac{0{,}1971\ \text{m}}{\Delta t} \qquad v = \frac{2\pi \cdot 0{,}251\ \text{m}}{T}
```

Sentripetalakselerasjon og kraften fra veggen:

```latex
a = \frac{v^2}{r} \qquad F = \frac{m v^2}{r}
```

Arbeid fra én spole og energi fra kondensatorene:

```latex
W = \tfrac{7}{10} m \left( v_{ut}^2 - v_{inn}^2 \right) \qquad E_C = \tfrac{1}{2} C \left( U_1^2 - U_2^2 \right)
```

Faktoren er 7/10 og ikke 1/2 fordi kula ruller: rotasjonsenergien er 2/5 av den translatoriske, så den totale kinetiske energien er 7/10 mv². Det er samme grunn som gir 10/7 i rampeformelen i fase 5. Virkningsgraden er W delt på E\_C. Forvent et lavt tall, trolig noen få prosent.

Ved 10 m/s er sentripetalakselerasjonen rundt 400 m/s², eller omtrent 40 g. Kraften fra veggen blir da rundt 4,5 N.

### Usikkerhet

- Portenes plassering er gitt av 3D-printen, med rundt ±0,5 mm usikkerhet. Det gir rundt 0,5 % på sektorfarten og rundt 1 til 1,5 % på 50 mm-strekningen.
- Tiden måles med `micros()`, og forsinkelsen i avbruddet er noen få mikrosekunder. Ved 10 m/s er sektortiden rundt 20 ms, så dette er smått.
- Den største usikkerheten blir trolig spredningen mellom kjøringene. Den er grunnen til at du tar 10 kjøringer.
- a = v²/r forutsetter konstant fart. I sektorene der spolen trekker, har kula også baneakselerasjon. Skriv det som en begrensning.

### Gode figurer til rapporten

- Farten mot rundenummer for 12, 18 og 24 V i samme diagram.
- Δv per puls mot spenningen fra prototypen.
- Oscilloskopbilde av gate, drain og kondensatorspenning under én puls.
- Utrullingskurven: farten mot tid uten spoler.

## Feilsøking

De fleste feilene er en manglende felles minus, en snudd komponent eller lys som lekker inn i portene. Sjekk dem først.

| Symptom | Trolig årsak | Gjør dette |
| --- | --- | --- |
| Porten reagerer ikke | Mottakeren står feil vei, eller den er en fotodiode | Snu den. Hjelper ikke det, øk 10 kΩ til 47 eller 100 kΩ |
| Flere flanker per passering | Lys fra rommet, eller manglende 100 nF ved 74HC14 | Svart tape over porten, sjekk kondensatoren |
| Porten utløses uten kule | Ubrukte innganger på 74HC14 henger løse | Koble alle ubrukte innganger til GND |
| Skjermen svarer ikke | Feil rekkefølge på pinnene, eller feil adresse | Sjekk merkingen på skjermen, kjør I2C-skanner |
| LED-en i fase 3 lyser hele tiden | MOSFET-en er snudd, eller gate mangler pull-down | Sjekk G-D-S med teksten mot deg, og 10 kΩ fra gate til source |
| LED-en lyser aldri | Mangler felles minus, eller nødstoppen er inne | Mål 12 V på TC4427 pinne 6, og 0/12 V på gate |
| Spolen blinker ved oppstart | Utgangen er ikke lav først i `setup()`, eller feil pinne | Flytt `digitalWrite(LOW)` helt først, bruk pinnene i tabellen |
| Forsyningen går i strømbegrensning | Kondensatorene lades opp | Normalt ved start. Vent, eller øk strømgrensen |
| Toppen på drain er over 90 V | UF5408 eller TVS-dioden står feil vei eller mangler | Slå av straks, sjekk stripene mot figur 5 |
| Farten ut er lavere enn inn | Pulsen slutter for sent | Øk marginen, eller kort ned maks puls |
| Svak eller ingen kraft | Dårlig lodding på spolen, eller lakk igjen på endene | Mål motstanden over spolen på nytt |
| Sikringen går | Kortslutning i kraftblokka, eller kondensatorene lades for fort | Sjekk C+ mot C-, start forsyningen på 0 V |
| ESP32 starter på nytt under pulsen | Støy fra kraftløkka | Kortere og tvunnede ledninger, felles minus bare i ett punkt |
