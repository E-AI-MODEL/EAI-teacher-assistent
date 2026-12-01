# Productiemethode v1 — onafhankelijke VO-kennis

Status: kandidaat, 1 december 2026. Uitwerking van [vulplan](../PLAN-VAN-AANPAK.md) en [G01–G05](../register/fill-protocol.json). Basiscommit f9f722f40fbd6c6b16b829a289cadaa2f40ece55. Masterregister v0.2, 337 recordcategorieën, 52 contracten, 66 relaties en 82 indexdimensies blijven leidend. Geen nieuwe taxonomie, verplichte EAI-classificatie, lesmethode, software of AI-rol.

## Reconstructie

De historische curriculumverzameling heeft drie onderscheiden lagen: bronitems, afgeleide leerknopen en leerpaden. Het implementatieplan houdt deze lagen los van SSOT; de loader vertaalt bestaande velden naar appcontext. De metadata vermeldt semantische verrijking van de oude doelen en afleiding uit FoUitwerking/FoIllustratie voor de vernieuwde doelen. De oorspronkelijke prompt/code waarmee de leerknopen werden gemaakt is niet teruggevonden. De precieze generatievolgorde en modelconfiguratie blijven onbekend.

Een tweede, afzonderlijke werkwijze is aantoonbaar in de Classroom-lesvoorbereidingsgenerator: vak, niveau, klas, lesdoel, leerpad, didactische route, bestaande microstappen en misconcepties vormen invoer. De generator vraagt gestructureerde succescriteria, start-, check- en exitvragen, verwachte misconcepties en concrete interventies. De historische caller gebruikt de eerste tien microstappen en misconcepties per vak, met het eerste leerpad als mogelijke fallback. Dit garandeert geen doelgerichte context. De generator gebruikte destijds SSOT 16.2; dat is geen voorwaarde voor de nieuwe databank. Het Classroom-plan onderscheidt concept, docentbewerking, startversie en werkversie. Opschoning is geen inhoudelijke controle. Dit is bewijs van het generatorontwerp, niet bewijs van uitvoering of van de herkomst van de 170 leerknopen.

| Historische laag (2025) | Nodes | Microstappen | Misconcepties | Voorkennisverwijzingen | Beheersingsbeschrijvingen | Illustraties |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| huidig_ob | 75 | 303 | 226 | 57 | 213 | 225 |
| nieuw_ob | 95 | 484 | 0 | 0 | 95 | 373 |
| Samen | 170 | 787 | 226 | 57 | 308 | 598 |

Bronarrays teruggelezen en geteld. Verder 174 bronitems, 55 paden en 109 path-relatie-items. Geen telling van zelfstandige, toegelaten kennis. Alle 95 vernieuwde nodes hebben lege misconceptie- en voorkennisarrays. Dat toont ontbrekende uitwerking, niet dat ieder doel zulke velden vereist. Sommige microstappen bevatten een hele reeks activiteiten; sommige beheersingsbeschrijvingen herhalen de doelzin. Bij schrijven is spreken als voorkennis geregistreerd zonder aangetoonde noodzakelijkheid. Bij breuken is de uitspraak over breuk en deling te onbepaald als misconceptie: een breuk kan juist een deling aanduiden bij een niet-nulnoemer. Behoud de bron; verbeter de afleiding. Zie [bronbewijs en referentiekandidaten](historical-method-evidence.json).

## Productie per afgebakend doel of algemene kennisvraag

| Werkstap | Opbrengst |
| --- | --- |
| 0. Bevries opdracht | Exacte bronpassages, actor, curriculumeditie, geldigheid/cohort, niveau, context, register- en profielversies; volledige inventaris van brononderdelen. Onbekend blijft onbekend. |
| 1. Haal breed op | Actuele officiële bronnen, vakliteratuur, bestaande kandidaten, eerdere data en productievoorbeelden, varianten en tegenbewijs. Bewaar rechten, herkomst en ontbrekende bronnen. Historische SSOT/Hub zijn vergelijkingsmateriaal, niet leidend. |
| 2. Ontleed | Concepten, feiten, relaties, procedures, representaties, geldigheidsgrenzen en menselijke handelingen. Onderscheid microconcept, kenniselement, microhandeling, microbeslissing en microstap. Splits alleen bij inhoudelijk verschil. |
| 3. Concretiseer | Behoud brondoel en uitwerkingen; afgeleide doelen en criteria krijgen eigen identiteit. Onderzoek noodzakelijke versus behulpzame voorkennis, alternatieve routes en context. Schooldoel is geen leerlingprestatie. |
| 4. Verrijk | Alle toepasselijke recordtypen met vast profiel: uitleg, voorbeelden, tegenvoorbeelden, taken, mogelijke fouten, diagnostiek, interventies, vervolgcontrole, bewijsvoorwaarden en andere relevante inhoud. Werk concrete vragen en correcte oplossingen uit. |
| 5. Verbind | Raadpleeg bestaande records voor nieuw ID; deel alleen werkelijk gelijkwaardige betekenis. Bestaande relatietypen met richting, endpoints, reden, voorwaarden en herkomst. Behoud varianten. |
| 6. Zoek gaten | Vergelijk ieder brononderdeel en relevante familie met de uitvoer. Registreer aanwezig, ontbrekend, onbekend of gemotiveerd niet-toepasselijk. Geen vaste aantalsquota of verzinsels. |
| 7. Controleer en herstel | Structurele validatie, afzonderlijke bron-, vakinhoudelijke, didactische, relationele en rechtenreview. Bewaar revisies; hercontroleer getroffen én vergelijkbare records. |
| 8. Lever uit | Kandidaatbatch, manifest, relaties, dekkingsdelta, herkomst, vergelijking, revisies en controles afzonderlijk. Toelating volgens G01–G05. |

## Expliciete controle op toepasselijke families

| Family | Productievraag |
| --- | --- |
| F01 | Welke exacte bron, doelversie, actor en context? |
| F02 | Welke begrippen, eigenschappen, relaties, modellen, uitzonderingen en representaties? |
| F03 | Welke menselijke handelingen, keuzes, microstappen en alternatieve routes? |
| F04 | Welke afgeleide doelen en concrete criteria? |
| F05 | Welke noodzakelijke of behulpzame voorkennis, ontwikkelings- en herstelroutes? |
| F06 | Welke didactische principes of modellen, onder welke voorwaarden? Geen verplicht model. |
| F07 | Welke uitleg, instructie, werkvormen, representaties, voorbeelden en varianten? |
| F08 | Welke concrete vragen en taken, geldige referentie-uitwerkingen en criteria? |
| F09 | Welke specifieke responsen, fouten, signalen, concurrerende verklaringen en onderscheidende vervolgvragen? |
| F10 | Welke feedback, interventies, fixes, commands, ondersteuning en afbouw; wanneer niet; welke vervolgcontrole? |
| F11 | Welke beoordeling en bewijsvormen; hulp-, tijd- en contextvoorwaarden; wat tonen ze niet aan? |
| F12 | Welke relevante strategie-, reflectie-, zelfregulatie- of pedagogische kennis? |
| F13 | Welke verdelingen van menselijke handelingen en toepassingen met/zonder hulpmiddelen? Geen verplichte AI-rol. |
| F14 | Welke bronpassages, definities, onderbouwingen, beperkingen en reviewbevindingen? |

Deze inventaris is een controle op gemiste inhoud, geen verplicht record per familie. Gebruik bestaande profielen en typegebonden acceptatie- en afkeurgrenzen. Algemene kennis en contextspecifieke toepassing blijven apart.

Illustratieve relatieketen: doel --targets_action--> handeling; doel --has_success_criterion--> criterium; taak --assesses--> criterium; taak --has_response_pattern--> mogelijk antwoordpatroon; antwoordpatroon --may_indicate--> hypothese; gerichte vraag --investigates--> hypothese; interventie --addresses--> behoefte; interventie --has_followup_criterion--> vervolgcriterium. Per relatie blijven bestaande domein/bereik en feitelijke voorwaarden beslissend. Een fout kan verschillende verklaringen hebben. Een nieuwe goede uitvoering is geen bewijs van retentie of transfer zonder passende afzonderlijke taak en omstandigheden.

## Vergelijkingsproef vóór opschaling

Zes contrasterende referentiekandidaten in het bewijsregister zijn ontwikkel- en reviewcases, geen goedgekeurde kwaliteitsbaseline. Eerste uitwerking: breuken/decimalen/procenten en doelgericht schrijven. Kunst, bewegen, schoolactor en vernieuwde bovenbouw zijn aanvullende tegenproeven. Praktijkonderwijs en beroepsgerichte keuzevakken worden toegevoegd zodra de exacte broncontext is vastgelegd. Geen beperking van landelijke reikwijdte. Eerst scope per case bevriezen, vervolgens volledige kandidaatbundels volgens bestaande contracten. Een onafhankelijke beoordelaar toetst de inhoud; een aparte, vooraf niet aan de maker getoonde controleset blijft nodig.

Vergelijk per profiel en vergelijkbare context concrete veldinhoud, betekenisverlies, vakfouten, ontbrekende varianten, relatievoorwaarden, bewijs, rechten en zelfstandige bruikbaarheid. Vergelijk begin, midden en einde van batches. Geen totaalscore of lagere eisen bij grotere batches. Bij ernstige fout, afgebroken output, bronverlies of onverklaarde verschraling: stop toelating van getroffen pakket, onderzoek, herstel en hercontroleer. Werkpakketten mogen parallel lopen; geen losse bronimport zonder aansluitingstoets.

De 731 nog niet inhoudelijk beoordeelde locatorroutes, 449 ongeclassificeerde blobpaden en 42 te beoordelen curriculumvergelijkingsrelaties blijven in hun bestaande registers. Normalisatie van bovenbouw/keuzevakken, syllabi, andere doelsets en praktijkonderwijs blijft een apart bronspoor. Geen wijziging aan bestaande dekkingsstatus. Nog geen nieuwe productiebatch, onafhankelijke inhoudsreview, empirische validatie, rechtenvrijgave of overdrachtsproef.
