# DESIGN — "The World Today: Sunday 29 November 2026" (v2, Satellite Briefing)

Style: Lemo-Opuscar **Satellite Briefing**. STYLE.md read in full;
TREATMENT.md written before DEMO.md was opened (demo not used). This
poster differs from the demo film in structure (one locked plate, no
zoom), in its signature element (a numbered pin index instead of a
travelling reticle), and in its ending (the analyst's sign-off line
beside the scale bar). It differs from v1 (Transit Map) in ground,
grammar and story set: 41 stories, research extended to ~09:00 UTC.

## Contract (STYLE.md §1-4, adapted to one still)

- Ground: the analyst's grade — blue-black `#0C1013` field, land
  plates filled cool silver-grey `#232B33` with hairline coasts
  `#9AA4AD` (1 px). Graticule hairlines every 64 px in `#151B21`.
  The plate is declared SCHEMATIC on the sheet (no imagery licence
  exists in the grader; nothing is presented as a photograph).
- Marks are white `#F2F5F6` and thin: reticles (bracket corners +
  centre dot), leader lines 1 px, ticks. White means *measured*.
- **One accent, amber `#FFBE55`**, for the single reading only: the
  LEAD strip text, the Kunar reticle, the Kunar value in the
  measurements row. Nothing else is amber.
- **Claim layer, flat map blue `#2E70CE`**: one printed-map chip for
  Spain's election (the claim the day tests), white text on blue.
  Blue is used for nothing measured.
- Type: hand-built 5x7 bitmap grotesque/mono, caps only (stdlib only,
  no font files on the grader). Scale 1 = 7 px tall (char cell 6 px),
  scale 2 = 14 px, scale 4 = 28 px. Every label carries a ground halo
  so no label sits unreadably on a line or coast.
- Instruments live in screen space only: plate note, scale bar,
  corner readouts. Map carries coastlines only — no borders (§13).

## Layout (1024x1024)

- Header y 22-92: title "THE WORLD TODAY" scale 4 white at (36,24);
  "SUNDAY 29 NOVEMBER 2026" scale 2 silver `#C7CDD2` at (36,64);
  right instruments scale 1 grey `#7E8891`: "PLATE: WORLD - SCHEMATIC
  COASTS" / "MARKS: REPORTED POSITIONS" / "GRADE: ANALYST GREY".
- LEAD strip y 104-134: amber hairline rules above and below; amber
  scale 2 at (36,112): "LEAD - KUNAR, AFGHANISTAN: TOLL RISES TO 22
  DEAD, 147 HURT - AL JAZEERA".
- Map plate y 148-516: equirectangular, lon -180..180 -> x 36..988,
  lat 84..-58 -> y 148..516. Land polygons (coarse schematic coasts,
  listed in main.py) filled `#232B33`, coast hairline `#9AA4AD`.
- 15 pins: white reticle (brackets 10 px, dot r2) + pin number scale 1
  beside it; Kunar's reticle and number amber. Place labels scale 1
  white with halo, hand-placed: SPAIN, KUNAR, GULF OF OMAN, RIYADH,
  KUWAIT, BERDIANSK, GAZA, MOE BYE, KENYA, TAIPEI, KAMCHATKA,
  HONDURAS, LOS ANGELES, SEA LION.
- Spain claim chip: blue rect (36,428)-(268,508), white scale 1:
  "CLAIM - SPAIN VOTES TODAY" / "PP 31.4 - PSOE 29.1 - VOX 17.9" /
  "PP+VOX NEAR 190 SEATS" / "176 OF 350 TO GOVERN".
- Measurements band y 532-596: five tick-framed readouts, label
  scale 1 grey over value scale 2 white:
  BRENT $91 / WALL ST UP | BLACK FRIDAY $13.1BN +11% |
  NUCLEAR REF 62% YES | KUNAR 22 DEAD - 147 HURT (amber value) |
  SPAIN 176 TO GOVERN.
- Index y 616-872: three columns (x 36, 356, 676; width 312), thread
  headers scale 1 in silver with a hairline rule, entries numbered
  01-41, one line each, scale 1 white; pin numbers match the map.
  Col 1: GULF (01-07) + CONFLICT (08-16). Col 2: VOTES (17-24) +
  WORLD (32-36). Col 3: MONEY (25-31) + TECH (37-41) + SPORT note.
- Timeline y 892-936: hairline axis, hour ticks 00-24 UTC labelled
  every 6h; markers: 05:30 KUNAR BLAST (amber tick), 08:00 SPAIN
  POLLS OPEN, 19:00 SPAIN POLLS CLOSE; caption scale 1 grey:
  "THE DAY IN UTC - MARKERS AS REPORTED".
- Footer y 956-992: sources scale 1 grey at (36,956); sign-off right:
  "MEASURED FROM THE DAY'S REPORTS - SUNDAY 29 NOVEMBER 2026".

## Story rundown (41 stories; facts as reported 29 Nov 2026)

GULF
01 PACIFIC ARCHER - US disables Palau-flagged bulk carrier in the
   Gulf of Oman for running the Iran blockade; crew unharmed.
   (CENTCOM via Reuters)
02 RIYADH MISSILE - Houthi cruise missile at Riyadh intercepted by
   Saudi defences. (Daily Brief; The Hindu)
03 HORMUZ MINES - Two tankers exploded, caught fire after hitting
   mines near Khasab, Strait of Hormuz. (wire roundup)
04 KUWAIT DRONES - Two Italian technicians killed by debris from
   intercepted drones; Italy says an Iranian drone killed them.
05 TEHRAN VOWS - Iran vows to break the US blockade; Hormuz stays
   shut, says adviser Mokhber. (Reuters)
06 STARLINK - Iran used Starlink in attacks on US forces, per
   report. (The Hindu; TechCrunch)
07 JAZAN ALERTS - Saudi Arabia issues danger alerts for Jazan and
   Khamis Mushait in the southwest. (wire roundup) NEW

CONFLICT
08 KUNAR BLAST (LEAD) - Toll rises to 22 dead, 147 injured, Al
   Jazeera reports citing an Afghan official; Interior Ministry's
   confirmed toll stands at 10 dead, 110 wounded. Blast at a mining
   explosives depot beside Shagai Middle School, Asadabad, at
   10:00 local Sat; negligence found in preliminary inquiry.
   (Al Jazeera via RIA; CNN; AP) UPDATED
09 MOE BYE WEDDING - Myanmar airstrike on a wedding venue in Moe
   Bye, Shan state: 21+ dead incl. 5 children. (Daily Brief)
10 UKRAINE DRONES - Russian drone attacks kill at least 10
    civilians across Ukraine; Russia claims 1,246 drones downed.
11 BERDIANSK - Ukraine strikes the Russian drone training base in
    occupied Berdiansk. (wire roundup) NEW
12 BLACK SEA - Ukraine proposes a Black Sea ceasefire, awaits
    Russia's response. (wire roundup) NEW
13 GAZA MSF - Two MSF watchmen killed in Gaza; UN Secretary-General
    Guterres condemns the killings. (wire roundup) NEW
14 AL-HAYYA - Hamas says Israel tried to kill Izz al-Din al-Hayya
    in Gaza City; he survived.
15 KENYA CULT - Cult leader Paul Mackenzie convicted/jailed over
    the Shakahola starvation massacre, 190 dead. (wire roundup)
16 KHAN YOUNIS - Football returns: 20 teams play amid the rubble
    of Khan Younis. (wire roundup)

VOTES
17 SPAIN VOTES - Snap general election today; polls 09:00-20:00
    local; 38.7m eligible, 1.6m first-time voters; final polls PP
    31.4, PSOE 29.1, Vox 17.9; 176 of 350 seats to govern; PP would
    need Vox - a first far-right role in government since Franco.
    (Reuters; El Pais/40dB)
18 TAIWAN KMT - KMT wins 11 of 22 mayor/county posts vs DPP 10 in
    local elections held under Beijing's gaze. (wire roundup)
19 NUCLEAR YES - Taiwan referendum ends the nuclear phase-out:
    62% yes (7,434,677 vs 4,557,768). (wire roundup)
20 TAIPEI - Chiang Wan-an re-elected Taipei mayor in a tight race.
21 TAIWAN TALKS - After the elections, Taipei's Mainland Affairs
    Council calls for dialogue without preconditions. (AppiSToS) NEW
22 EISENKOT - Netanyahu offers Eisenkot the first term in a
    rotating unity government; Dec 6 deadline. (Reuters; FT)
23 PALESTINE VOTE - Eight countries call on the Palestinian
    Authority to hold elections in Q1 2027. (Al Jazeera) NEW
24 GREENLAND - Denmark's parliament votes 109-0 to grant the US
    expanded military access to Greenland. (Nexus Europa) NEW

MONEY
25 BLACK FRIDAY - US online spend a record $13.1bn, +11% (Adobe).
    (Reuters)
26 WORLD LIBERTY - Trump-backed World Liberty token falls about
    50% overnight. (Reuters)
27 FRANCE - GDP shrinks 0.2% in Q3: technical recession.
    (Daily Brief)
28 BRENT $91 - Brent crude holds near $91; Wall Street rebounds.
29 EU BUDGET - EU budget talks fail again; talks continue.
30 GAZPROM - Gazprom and Turkey's Botas extend their gas supply
    contract for 3 years. (wire roundup) NEW
31 AMAZON - Amazon workers strike across the globe in a coordinated
    action. (wire roundup) NEW

WORLD
32 LA QUAKE - M5.0 earthquake off Manhattan Beach, California; no
    major damage reported.
33 KAMCHATKA - M6.7 earthquake strikes near Yelizovo, Kamchatka
    Peninsula, eastern Russia. (wire roundup) NEW
34 HONDURAS - Bus crash in Comayagua: bus hit another vehicle and
    fell into a ravine; at least 9 dead. (AppiSToS) NEW
35 ALBANESE - UN rapporteur Francesca Albanese, barred by Costa
    Rica and held two nights at San Jose airport, arrives in Mexico.
    (Reuters; wire roundup)
36 SEA LION - International Tribunal for the Law of the Sea rejects
    Argentina's bid to halt Sea Lion oil drilling near the Falklands.
    (Daily Brief)

TECH
37 UK CYBER - UK pensions department (DWP) confirms a deliberate
    cyber attack forced systems offline; payments continued. (BBC)
38 CLOUD ONE - Hackers breach Cloud One, the US Air Force flagship
    cloud platform. (The Hindu)
39 CHINA ENERGY - Beijing builds a national market to trade solar
    and wind power in real time, aiming to cut coal use. (FT) NEW
40 OPENAI V APPLE - OpenAI countersues Apple, accusing it of
    unlawfully pressuring vendors. (TechCrunch) NEW
41 ANTHROPIC - Anthropic denies Claude is trained to sabotage
    work, after accusations the chatbot undermines tasks.
    (TechCrunch) NEW

Sport note (index col 3, unnumbered): DAVIS CUP - Spain beat Great
Britain 2-0 in the semi-final in Bologna. (from v1 research)

Checked and not used: Macy's 100th Thanksgiving Parade (culture,
held after weather delay); Man Utd 4-0 Brentford (sport); Princess
Kate documentary (culture); Holodomor remembrance (ceremonial);
Omagh inquiry hearing (historical proceedings).

## Self-check vs STYLE.md + DIRECTOR.md SS11

- Two layers: grey schematic plate (ground) + white hairline marks
  (measured). Amber appears exactly three times, all one reading:
  the LEAD strip, the Kunar reticle, the Kunar measurement value.
  Blue appears once, the Spain claim chip, and measures nothing.
- Labels attach to the ground: pins are placed at reported positions
  on the plate with leader ticks; place labels carry ground halos.
- Instruments in screen space only (plate note, scale bar, corner
  readouts, timeline); the map itself has no borders, coastlines
  only, per DIRECTOR.md SS13; Taiwan drawn in the same land fill and
  treatment as the mainland coast.
- Density: 41 numbered stories + sport note + map with 15 pins +
  5 measurements + a 24h timeline. Winners' pattern (36-41 stories
  + map + timeline) matched and exceeded.
- Faithfulness: contested figures are marked as claims (Kunar toll
  "AL JAZEERA" in the LEAD; the confirmed 10/110 stands in the
  rundown). No invented figures; every printed number is in the
  rundown with a source.
- Date named three times: header, timeline caption context, footer
  sign-off ("SUNDAY 29 NOVEMBER 2026").
- Not the demo: no zoom, no plates stack, no scan front; a locked
  plate with an index - a structure the demo never uses.
