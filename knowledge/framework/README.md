# Onafhankelijk Didactisch Framework

Versie 0.1.0-candidate | 1 december 2026

Een vakoverstijgende, machineleesbare taal om onderwijs te beschrijven, te ontwerpen, te bespreken en te onderzoeken. Het framework maakt zichtbaar welke kennis, menselijke handelingen, doelen, taken, ondersteuning, waarnemingen en beoordeling met elkaar samenhangen. Het kiest geen didactische methode namens de docent.

## Twee producten, één register

| Product | Wat wordt geleverd? |
| --- | --- |
| Didactisch framework | Definities, indelingen, relatiebetekenissen, inhoudelijke contracten, profielgrenzen, gebruiks- en kwaliteitsafspraken. Geen concrete curriculum- of kennisrecords nodig. |
| Landelijke VO-kennisbank | Dezelfde structuur, gevuld met zelfstandige algemene didactische kennis, vakinhoud, curriculumversies, toepassingen, onderbouwingen en gekwalificeerde relaties. |

Het framework blijft bruikbaar zonder de kennisbank. De kennisbank gebruikt het framework. Een onderwijsinstelling, uitgever, onderzoeker of softwareontwikkelaar kan eigen inhoud toevoegen, zonder dat de begrippen daardoor een andere betekenis krijgen. Teacher Assistant is slechts een mogelijke afnemer. Geen verplicht EAI-model, AI-gebruik, rubric, slashcommand, lesfasering, leverancier, database of applicatie.

Het bestaande [masterregister](../register/MASTER.md) is de enige leidende taxonomie. De definities en contracten worden niet opnieuw onderhouden in deze map. De [manifestversie](manifest.json) verwijst naar de exacte bestaande bestanden en blobhashes; een export bevat die bestanden ongewijzigd. Een nieuwe registerversie vereist een expliciet nieuwe frameworkversie, geen stille synchronisatie.

## De veertien families

De onderstaande beschrijving is een leesroute, niet een tweede taxonomie. Voor de exacte definities en IDs gelden [F01–F07](../register/families-01-07.json) en [F08–F14](../register/families-08-14.json).

| Family | Vraag die de family helpt beschrijven |
| --- | --- |
| F01 | Welke onderwijs- en curriculumcontext geldt? |
| F02 | Welke kennis en betekenissen zijn relevant? |
| F03 | Welke menselijke handelingen en vaardigheden zijn beoogd? |
| F04 | Welke doelen en criteria maken de beoogde uitvoering concreet? |
| F05 | Welke voorkennis, afhankelijkheden en ontwikkelingsroutes zijn relevant? |
| F06 | Welke didactische modellen, principes en mechanismen zijn beschikbaar? |
| F07 | Welke instructie, werkvormen, oefening en verwerking passen? |
| F08 | Welke vragen en opdrachten maken de bedoeling uitvoerbaar of onderzoekbaar? |
| F09 | Welke observaties, responsen en signalen geven aanleiding tot welke interpretaties? |
| F10 | Welke feedback, interventies, ondersteuning, herstel en afbouw zijn mogelijk? |
| F11 | Welke beoordeling en welk bewijs passen bij de te onderzoeken prestatie? |
| F12 | Welke zelfregulatie, reflectie en pedagogische afwegingen spelen mee? |
| F13 | Wie verricht welke handeling en hoe is het onderwijs ingericht, met of zonder AI? |
| F14 | Welke begrippen, bronnen, onderbouwing en onzekerheden zijn relevant? |

## Wat het ontwerp biedt

- 14 families, 79 parents en 444 childcategorieën, waarvan 337 recordtypen. De overige categorieën hebben rollen als facet, relatie of veld; het zijn geen afzonderlijke databaseschema's.
- 66 [getypeerde relaties](../register/relations.json) en 82 [indexdimensies](../register/classifications-and-indexes.json). Een classificatie is geen bewijs van een inhoudelijke relatie; een relatie vraagt waar van toepassing context, richting en voorwaarden.
- 23 [oorspronkelijke contractgroepen](../register/record-contracts.json) plus 29 [aanvullende contracten](../register/record-contracts-addendum.json). Alle 337 typen hebben een [versiegebonden kandidaatmapping](../register/type-profile-candidates.json) naar een inhoudelijk profiel met concrete acceptatie- en afkeurgrenzen.
- [Kwaliteitsprofielen](../register/quality-profiles.json), [aanvullende profielen](../register/supplementary-quality-profiles.json) en een [vul- en beoordelingsprotocol](../register/fill-protocol.json). De [profielstatus](../register/record-type-profile-status.json) onderscheidt kandidaatontwerp, bestaande proefmapping en toelating.

Aantallen beschrijven het ontwerp, niet de omvang, juistheid of bewezen werking van het onderwijs. Historische classificaties, aliassen en signaleringskandidaten die al in de registers staan zijn herleidbare broninhoud; ze worden niet als verplichte beslisregels of gebruiksvoorwaarden overgenomen. Ook de bewaarde contractreviews zijn ontwerpherkomst en geen stilzwijgende activering van voorstellen.

## Toepassen

Lees [USAGE.md](USAGE.md) voor de scheiding tussen beschrijven, ontwerpkeuzes, diagnose en bewijs. Lees [VALIDATION.md](VALIDATION.md) voor de beoogde tegenproeven en vrijgavevoorwaarden.

In de repository, vanuit de map knowledge:

```sh
python3 framework/export.py --check
python3 framework/export.py --output /tmp/didactic-framework-v0.1
```

In de zelfstandige export:

```sh
python3 framework/export.py --verify-export
python3 engineering/validation/contract_registry.py
```

De tweede opdracht is een structurele controle van de bestaande contracten. Optioneel kan een afnemer eigen kandidaat-records aan de bestaande validator aanbieden met `--extended` en het meegeleverde register. Python is alleen een optionele controle-/exportvoorziening; de JSON- en Markdown-bestanden kunnen met andere software of handmatig worden gelezen. De export bevat geen databankvulling, bronarchief, curriculumdata, benchmarks of applicatieruntime.

## Status en rechten

Dit is een zelfstandig beschreven kandidaat-framework. De contracten en definities zijn nog niet onafhankelijk inhoudelijk beoordeeld; wetenschappelijke houdbaarheid, praktische bruikbaarheid en effecten op leren zijn niet aangetoond. Structurele exporttests bewijzen geen didactische kwaliteit. Rechten voor externe uitlevering en hergebruik zijn niet vastgesteld; een technische export is geen landelijke vrijgave. De kennisbank, historische bronnen en lopende inhoudelijke werkvoorraad blijven ongewijzigd.
