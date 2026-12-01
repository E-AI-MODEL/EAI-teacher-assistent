# Herhaalbare productie-instructies v1 (kandidaat)

Gebruik met [productiemethode](PRODUCTION-METHOD.md), [vulprotocol](../register/fill-protocol.json) en masterregister v0.2. Mens of taalmodel kan de stappen uitvoeren. Dit is een werkinstructie, geen inhoudelijke voorwaarde voor gebruik van de kennisbank.

## A. Intake en broninventaris

Bevries werkpakket-ID, exacte brontekst met locators en hashes, actor, curriculumeditie, juridische status, doelgroep en context, registerversies, contractmapping en toepasselijke velddefinities, bestaande kandidaten, vergelijkingsbronnen en rechtenstatus. Noteer onbekende of conflicterende informatie. Inventariseer alle brononderdelen, uitwerkingen, illustraties, contextvarianten en relevante kennissoorten. Bewaar de volledige bron; onderscheid officiële doeltekst van illustratie, afleiding en voorbeeld. Geen stille selectie. Bij een te groot werkpakket: splits op een inhoudelijke grens en registreer resterend bereik.

## B. Decompositie

Per afgebakende bronpassage:
- Definieer begrippen en kenniselementen met onderscheidende kenmerken, relaties, geldigheidsgrenzen, betekenisvolle representaties en relevante voorbeelden/tegenvoorbeelden.
- Scheid kennis en handeling; onderscheid microhandeling, microbeslissing en microstap. Beschrijf doel, voorwaarde, resultaat en geldige alternatieven. Geen geforceerde volgorde.
- Formuleer concrete afgeleide doelen en criteria; vermeld afgedekte én niet-afgedekte brononderdelen. Geen verzonnen leerjaar, actorprestatie of wettelijke status.
- Onderzoek voorkennis en afhankelijkheid per context. Onderscheid noodzakelijk, behulpzaam en volgorde in context; motiveer vereiste verbanden.
- Zoek bestaande gelijkwaardige records. Hergebruik op betekenis en voorwaarden, niet woordoverlap.

Uitvoer: kandidaat-inventaris met bronlocators, bestaande recordtype-ID's, relaties, hiaten en onzekerheden. Nog geen toelating. Een ontbrekend contract of bronprobleem expliciet melden.

## C. Verrijking en verbinding

Gebruik de bevroren inventaris en per type opgeloste contractdefinities. Loop F01–F14 na op toepasselijkheid. Schrijf zelfstandige records volgens alle verplichte en relevante conditionele velden; geen betekenisloze vulling. Maak concrete vragen, opdrachten, voorbeelden, responsen en correcte referentie-uitwerkingen; benoem ook alternatief correcte en ambigue antwoorden. Beschrijf mogelijke misconceptie, fout, signaal, hypothese, concurrerende verklaring en diagnose afzonderlijk. Geen prevalentieclaim zonder onderzoek.

Verbind interventies aan een vastgestelde of vermoedelijke behoefte met voorwaarden, concrete instructies, grenzen, afbouw waar relevant en een vervolgcheck. Houd ondersteunde uitvoering, zelfstandigheid, retentie en transfer uit elkaar; geen fictieve prestatie. Vermeld onbekende evidentie en toepassingsgrenzen. Algemene didactiek blijft bruikbaar zonder app, historische codes of AI. Contextspecifieke varianten alleen bij relevant inhoudelijk verschil. Gebruik bestaande relatietypen met richting, endpoints, reden, voorwaarden en herkomst. Geen willekeurige aantallen, scores, lesfasering, placeholders of nieuwe taxonomie.

Uitvoer: kandidaatbatch in het bestaande schema, manifest, relaties, bron-/dekkingsdelta en hiateninventaris. Bewaar bron-ID's als herkomst.

## D. Tegentoets en herstel

Afzonderlijke beoordelaar gebruikt de exacte bronbundel en bevroren opdracht, niet uitsluitend de uitleg van de maker. Toets elk toepasselijk profiel aan zijn acceptatie- en afkeurgrens. Zoek doelverschuiving, niet herleidbare afleidingen, brede claims, onjuiste oplossingen, alternatieve geldige antwoorden, verkeerde actor, ongegronde voorkennis, niet-onderscheidende diagnosevragen, generieke interventies, hulp die de te toetsen handeling overneemt en historische afhankelijkheden. Vergelijk beoogd bereik met de broninventaris. Toets relatiebetekenis, richting, voorwaarden en alle referenties. Gebruik de negatieve voorbeelden in het referentieregister. Geef per bevinding record/relatie-ID, bronpassage, concrete fout, ernst, noodzakelijke reparatie en hercontroletest. Bewaar onzekerheid en tegenstrijdige resultaten.

Structurele controle:
```sh
python3 knowledge/engineering/validation/contract_registry.py
python3 knowledge/engineering/validation/validate.py <batch.json> --extended
```
Gebruik de vijf registry_versions uit de contractresolver. Structureel groen is geen semantische goedkeuring. Beoordeling met een model krijgt niet de status human_reviewed. Registreer wie of welk mechanisme wat heeft gecontroleerd. Volg G01–G05 en de vastgelegde kwaliteitsdimensies; herstel met nieuwe revisie en hercontrole, niet stille overschrijving.

## E. Reproduceerbaar werkpakket

Bewaar per run: bron- en contextmanifest met exacte hashes/locators; versie van deze instructies; vastgezette registerversies en profielen; werkelijk gebruikte invoer en eventuele prompts/modelconfiguratie (geen sleutels of leerlingdata); oorspronkelijke output; genormaliseerde kandidaatbatch; inventaris van toepasselijke families met hiaten/niet-toepasselijkheid; reviewbevindingen per record; herstelrevisies; validatie-uitvoer; bron- en dekkingsdelta. Bewaar afgebroken runs met status en resterend bereik. Interne of beperkte informatie krijgt passende interne herkomstverwijzing, geen openbare publicatie. Herlaad bij hervatten de bevroren opdracht; veranderde scope krijgt een nieuwe versie. Gebruik bestaande batch- en manifestformaten, geen nieuw inhoudsschema.

Volgende batch mag niet afhankelijk zijn van een eerder chatgesprek. Vergelijk met de bevroren referentieset en een ongeziene controleset zodra die inhoudelijk beoordeeld zijn. Geen automatische promotie tot toegelaten kennis; rechten- en onafhankelijke overdrachtsproef blijven verplicht.
