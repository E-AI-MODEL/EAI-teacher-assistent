# Plan van aanpak: opbouw en onderhoud van de landelijke VO-kennisbank

Versie 0.3.0-candidate | 30 november 2026 | Voor besluitvorming

## 1. Doel en afbakening

Een zelfstandig bruikbare, zelfverklarende inhoudelijke kennisbank voor het volledige Nederlandse voortgezet onderwijs. Een school, uitgever, onderzoeker of andere partij moet de kennis kunnen gebruiken, controleren, aanvullen en importeren zonder Teacher Assistant, een bepaald taalmodel, een bepaalde lesmethode of voorkennis van onze eerdere ontwikkelingen. De bank is een uitwerking van onze onderwijsvisie, geen verplicht didactisch stelsel.

Het bereik omvat praktijkonderwijs, alle vmbo-leerwegen, havo en vwo, onderbouw en bovenbouw, alle toepasselijke vakken, profielen, beroepsgerichte programma's en keuzeonderdelen. Ook talige, praktische, motorische, creatieve, sociale en vakoverstijgende handelingen. Officiële curriculumversies kunnen naast elkaar bestaan. Een leerjaar of niveau wordt alleen als officieel aangemerkt als dat uit de bron volgt; een afgeleide plaatsing krijgt een eigen status.

Het bestaande [masterregister](register/MASTER.md) is het vertrekpunt: 14 families, 79 parents, 444 childcategorieën, 66 relatietypen, 82 indexdimensies en 23 voorlopige contractgroepen. Deze aantallen beschrijven de ontwerpstructuur, niet de landelijke dekking. De taxonomie kan uitbreiden, maar geen bestaande inhoud of betekenis verliezen.

## 2. Vier verschillende soorten werk, één inhoudelijk doel

| Werkspoor | Werkelijke opbrengst | Werkwijze |
| --- | --- | --- |
| Bronbehoud | Volledige, herleidbare oorspronkelijke kennis | Inventariseer alle relevante bronnen, behoud bronversies en registreer ook overlap, onduidelijkheid en negatieve bevindingen. |
| Landelijke curriculumdekking | Doelcontexten met bronidentiteit, status en versie | Bouw de landelijke inventaris op uit aangewezen curriculumbronnen en geldige programma's. Registreer lacunes en niet-toepasselijke combinaties. |
| Kennisopbouw | Zelfstandige inhoudelijke records, classificaties en relaties | Normaliseer bestaande kennis, verbind deze en genereer ontbrekende of contextspecifieke inhoud. |
| Kwaliteit en uitlevering | Controleerbare, overdraagbare versies | Toets inhoud, relaties, bronherkomst, toepasbaarheid en zelfstandige bruikbaarheid; maak releases met expliciete status. |

De sporen kunnen naast elkaar lopen. Er is geen reden om alle broninventarisatie af te wachten voordat een gecontroleerde verzameling algemene kennis wordt opgebouwd. Wel geldt voor iedere nieuwe productiebatch hetzelfde vooraf vastgelegde inhoudscontract.

## 3. Onafhankelijkheid en behoud van bronnen

Er zijn drie afzonderlijke inhoudelijke lagen.

| Laag | Functie | Wat hoort er thuis? |
| --- | --- | --- |
| Bronarchief | Behoud en verantwoording | Oorspronkelijke bestanden, versies, bron-ID's, eigen terminologie, historische rubrics, flags, fixes, prompts, werkvormen, scores en routeringsregels. |
| Zelfstandige kennis | Het overdraagbare product | Heldere begripsdefinities, vakinhoud, doelen, succescriteria, taken, diagnostiek, werkvormen, herstelpatronen en andere kennis met neutrale identifiers en definities. |
| Contextspecifieke uitwerking | Concrete toepassing | Koppelingen tussen algemene kennis en een toepasselijk doel, vak, niveau, leerjaar, taak of onderwijscontext; voorwaarden en onderbouwing van de koppeling. |

Het bronarchief blijft behouden en doorzoekbaar. Een bronkopie is nog geen genormaliseerd kennisrecord en telt niet als landelijke dekking of bewezen kwaliteit. Verwijzingen naar eerdere applicaties zijn herkomstgegevens, geen vereiste voor gebruik. De bron mag aanleiding geven tot nieuwe kennis, maar geen verplicht model, rubric, score, slashcommand, fasering of AI-regel opleggen. De ontvanger kiest zelf zijn didactische inrichting.

De zelfstandige databank gebruikt gewone onderwijsbegrippen: bijvoorbeeld didactisch signaal, herstelpatroon en handelingsinstructie. Historische aliases kunnen via een bronkoppeling gevonden worden. AI-gerelateerde kennis blijft beschikbaar waar deze inhoudelijk relevant is, bijvoorbeeld bij een expliciet onderwijsdoel over AI. Zulke kennis vormt geen voorwaarde voor doelen of activiteiten die zonder AI uitgevoerd kunnen worden. Een onderwijshandeling met gewone materialen, docentondersteuning of zelfstandige uitvoering is volwaardig.

Niets wordt stilzwijgend weggeselecteerd. Inhoud die nog niet herleidbaar, beoordeeld of publiceerbaar is, krijgt een expliciete status en blijft in de passende bron- of werkverzameling beschikbaar. De eigenaar bepaalt de inhoudelijke reikwijdte. Oorspronkelijke rechten en beperkingen blijven per bron zichtbaar; geen individuele leerlinggegevens in de publieke uitlevering. Hergebruikrechten voor het overdraagbare product worden expliciet vastgelegd, niet afgeleid uit de aanwezigheid van een openbaar bronbestand.

## 4. Inhoudelijke contracten: vaste diepgang

De [recordcontracten](register/record-contracts.json) beschrijven de eerste 23 groepen. De [kwaliteitsprofielen](register/quality-profiles.json) werken deze uit naar vaste velden en inhoudelijke acceptatiecriteria. Ze zijn voorstellen, nog geen uitgevoerde controles. Een profiel wordt vóór gebruik vastgelegd met een versie en een definitie per veld. Voor elk actief childrecord moet een profiel zijn aangewezen; ontbreekt dat, dan wordt het eerst uitgewerkt. Niet alle 337 recordcategorieën hebben nu al een afzonderlijk profiel.

Elk zelfstandig record draagt een neutrale stabiele ID, type, profielversie, begrijpelijke naam, definitie, inhoud, toepassingsgebied, herkomst, revisie, kwaliteitsstatus en rechtenstatus. Classificaties en relaties worden toegevoegd waar relevant. Alle begrippen, waardelijsten en relatietypen zijn in dezelfde uitlevering verklaard. De gewone naam en inhoud zijn voldoende om het record te gebruiken.

Per profiel maken we onderscheid tussen:
- verplichte inhoud die concreet en bruikbaar ingevuld moet zijn;
- voorwaardelijke velden die alleen bij een beschreven toepassingssituatie nodig zijn;
- aanvullende verrijkingen die geen impliciete voorwaarde vormen.

Een verplichte waarde ontbreekt niet stilzwijgend. Onbekend, ontbrekend en niet van toepassing zijn verschillende toestanden. Een voorwaardelijk veld krijgt een onderbouwde reden als het niet van toepassing is. Onbekende of ontbrekende verplichte vakinhoud blijft een openstaand punt en blokkeert toelating tot een als gereed gemarkeerde verzameling. Geen tekst als 'diverse voorbeelden', 'passende interventie' of 'controleer begrip' als vervanging voor concrete uitwerking.

De inhoudelijke eisen blijven gelijk voor het eerste en het miljoenste record. Geen minimumwoordenaantal als maat voor kwaliteit en geen vast aantal misconcepties, microstappen of vragen per doel. Wel voldoende inhoud voor het beoogde gebruik: precieze betekenis, relevante varianten, voorwaarden, werkelijke vraagstelling, correcte uitwerking, toetsbare criteria en passende vervolgacties. Een kort correct record kan voldoende zijn; een lang generiek record niet.

## 5. Landelijke dekkingsinventaris

Maak eerst een versioneerbare lijst van de toepasselijke curriculumcontexten. Leg per officiële bron vast: instantie, exacte doeltekst, bron-ID, versie, geldigheidsperiode, juridische of voorbeeldmatige status, vak, schoolsoort/leerweg, domein en overige expliciete context. Maak afgeleide doelen apart. Geen automatisch aangenomen één-op-éénverdeling per leerjaar.

De werkeenheid voor vakspecifieke uitwerking is een afgebakend doel in een bepaalde toepasselijke context, gekoppeld aan gedeelde kenniselementen. Een doel kan meerdere contexten hebben. Kennis wordt niet gedupliceerd wanneer alleen de onderwijscontext verschilt. Verschillen in inhoud, verwachte handeling, toepassingsvoorwaarden en beheersingscriteria worden wel zelfstandig bewaard.

Per doelcontext leggen we per relevante family, parent of recordprofiel vast welke inhoud nodig is, welke records bestaan, welke relaties ontbreken en welke controles zijn uitgevoerd. Een dekkingsnoemer wordt afgeleid uit de vastgelegde toepasselijke contexten, niet uit een gefantaseerd kruisproduct van alle vakken, niveaus en leerjaren. Ontbrekende officiële bronnen blijven zichtbaar als inventarisatiegat.

Dekkingsstatus: onbekend, ontbreekt, deels aanwezig, aanwezig maar niet beoordeeld, beoordeeld, niet van toepassing (met reden). Registreer aantallen per vak, niveau, domein, curriculumversie en kennissoort. Geen landelijke volledigheidsclaim zolang de inventarisatie en relevante inhoudelijke dekking niet zijn aangetoond.

## 6. Werkvolgorde van iedere batch

| Stap | Werkwijze | Op te leveren |
| --- | --- | --- |
| 1. Scope bevriezen | Kies afgebakende broncollectie of doelcontexten. Leg bronversies, taxonomie, profielversies, toepasselijke velden en kwaliteitscriteria vast. | Batchmanifest met verwachte werkvoorraad. |
| 2. Bestaande kennis ophalen | Zoek reeds bestaande records, broninhoud, relaties, eerdere varianten en tegenbewijs. | Herleidbare invoerbundel; geen afhankelijkheid van eerdere chatberichten. |
| 3. Inhoud ontleden | Splits vakinhoud en menselijke handelingen op betekenisvol detailniveau. Onderscheid conceptuele samenstelling, procedure, voorwaardelijkheid en voorkennis. | Kenniselementen, microconcepten, microhandelingen, doelstructuur en relaties. |
| 4. Verrijken | Genereer of extraheer de relevante kennis volgens het bevroren profiel: succescriteria, instructie, diagnostiek, antwoordpatronen, interventies, exit tickets, beoordeling, retentie en transfer waar passend. | Volwaardige kandidaat-records met herkomst. |
| 5. Verbinden | Hergebruik gelijkwaardige kennis, leg contextspecifieke varianten vast en verbind records met getypeerde, gemotiveerde relaties. | Relatierecords, toepassingsvoorwaarden, zoekclassificaties. |
| 6. Controleren | Toets structuur, brongetrouwheid, vakinhoud, didactische passendheid, volledigheid, onafhankelijkheid en gebruiksrechten. | Controle-uitkomsten per record, profiel en batch. |
| 7. Herstellen | Corrigeer de gevonden tekortkomingen. Bewaar bron en revisies; voer de relevante controles opnieuw uit. | Herstelregister, nieuwe revisie, bewijs van hercontrole. |
| 8. Toelaten en uitleveren | Alleen records met voldoende status in de gereed-verzameling. Kandidaten en betwiste items blijven apart beschikbaar met hun echte status. | Versioneerbare kennisbatch, dekkingsupdate en wijzigingslog. |

Generatie vindt plaats in begrensde werkpakketten, niet in een steeds langer gesprek. Ieder werkpakket krijgt dezelfde versiegebonden instructies, voldoende broncontext en toepasselijke voorbeelden. Splits grote batches op in onafhankelijke stukken; latere records krijgen geen kleinere inhoudsopdracht om tokens, tijd of kosten te besparen. Bij contextverlies, afgebroken uitvoer of overschreden limiet: stop, bewaar voortgang en herhaal het onvoltooide deel.

## 7. Kwaliteitscontrole vóór toelating

| Controle | Vast te stellen | Afhandeling |
| --- | --- | --- |
| Bronbehoud | Bronversie, recordinventaris en herleidbaarheid kloppen; geen ongemeld verlies. | Afwijking blokkeert de claim dat bronextractie compleet is. |
| Structuur | Alle verplichte velden aanwezig en niet leeg; geldige types, IDs, classificaties en verwijzingen. | Ieder structureel defect herstellen; 100% controle van de batch. |
| Inhoudelijke volledigheid | Elk toepasselijk veld bevat betekenisvolle, specifieke informatie die het profiel vereist. | Geen acceptatie van opvultekst of ontbrekende uitwerking. |
| Vakinhoud | Feiten, begrippen, formules, argumenten, voorbeelden en antwoorden kloppen binnen de context. | Bronnen, referentie-uitwerkingen en waar passend berekening of deskundige beoordeling. |
| Didactische kwaliteit | Taak, verwachting, diagnostiek, ondersteuning en vervolgactie passen bij de beoogde kennis of handeling. | Beoordeel met concrete profielcriteria; onbekende werking niet als bewezen presenteren. |
| Relaties | Richting, doel, context, geldigheid en interpretatie zijn juist; geen onbewezen equivalentie of automatische diagnose. | Controle van endpoints en betekenis; herstel ontbrekende of onjuiste koppeling. |
| Onderbouwing | Bron ondersteunt de precieze bewering; synthetische voorbeelden zijn herkenbaar. | Geen claim over leren, effectiviteit of prevalentie zonder passende onderbouwing. |
| Onafhankelijkheid | Inhoud kan gebruikt worden zonder onze software, historische codes of voorgeschreven AI-rol. | Blokkeer gereed-uitlevering bij noodzakelijke externe of interne afhankelijkheid. |
| Uitlevering | Rechten, versie, documentatie en data zijn consistent en volledig genoeg voor overname. | Geen label gereed voor landelijk hergebruik als deze controle niet is uitgevoerd. |

Machinecontrole kan aanwezigheid, vorm, aantallen en verwijzingen toetsen. Dat bewijst geen vakinhoudelijke juistheid. Gebruik inhoudelijke beoordeling met vooraf gedefinieerde criteria en, waar nodig, vakdocenten of andere deskundigen. Automatische controles en modelbeoordelingen krijgen hun eigen status. Een steekproefcertificaat geldt niet voor ieder individueel record. Alleen daadwerkelijk beoordeelde records krijgen die beoordeling als status.

## 8. Voorkom verschraling tijdens opschaling

Vooraf maken we een bevroren referentieset met inhoudelijk beoordeelde, rijke records uit contrasterende onderwijscontexten en verschillende recordsoorten. Denk aan talige, wiskundige, praktische, creatieve en sociale handelingen, zonder de rest van het VO uit te sluiten. Neem ook negatieve voorbeelden op: een generieke invultekst, correct antwoord zonder onderbouwing, ontbrekend succescriterium, misleidende voorkennisrelatie, onjuiste oplossingsroute en een signalering die als diagnose wordt gepresenteerd. Een afzonderlijke, niet voor generatie gebruikte controleset voorkomt dat we alleen de voorbeelden leren nadoen.

Bij iedere batch meten we dezelfde kwaliteitsdimensies, per profiel en vergelijkbare context. Rapporteer ten minste:
- volledigheid van verplichte en toepasselijke velden (niet alleen veld-aanwezigheid);
- ontbrekende, onbekende en gemotiveerd niet-toepasselijke waarden afzonderlijk;
- aandeel concrete, inhoudelijk voldoende uitwerkingen volgens de vaste beoordelingscriteria;
- bron- en referentiecontrole, inhoudelijke fouten, ontbrekende relaties en status van herstel;
- mate van overlap, onterechte samenvoeging en betekenisverlies ten opzichte van bronnen;
- onafhankelijkheid en exporteerbaarheid.

Vergelijk begin, midden en einde van een batch, naast verschillen tussen opeenvolgende batches. Controleer alle records automatisch waar mogelijk. Voor inhoudelijke audit start het voorstel met een vooraf reproduceerbare, gestratificeerde steekproef van 10% met minimaal tien records per batch (alle records bij minder dan tien), aangevuld met vertegenwoordiging van elk actief profiel, onderwijscontext en generatiepositie. Controleer alle records met ernstige of twijfelachtige signalen en alle kritieke fouten in referentie-uitwerkingen. De omvang is een startafspraak, geen statistische garantie; kalibreer op de eerste gecontroleerde batches. Waar volledige vakinhoudelijke goedkeuring vereist is, blijft steekproefcontrole ontoereikend.

Een ernstige vakinhoudelijke fout, verkeerde diagnoseclaim, verloren broninhoud, ongerechtvaardigde overname van betekenis, onverklaarde afname van inhoudelijke volledigheid of noodzakelijke applicatieafhankelijkheid stopt toelating van het getroffen werkpakket. Bewaar kandidaten, onderzoek de oorzaak, vergroot de audit in de getroffen groep, herstel ook vergelijkbare records en hercontroleer. Geen verslechtering wegmiddelen in één totaalscore. Onbekende kwaliteit blijft onbekend.

Velddefinities en acceptatiecriteria veranderen alleen via een expliciete versieherziening met reden, migratieplan en controle van eerdere records. Een nieuw model, kortere prompt, andere bron of grotere batch is geen toestemming om de kwaliteitslat te verlagen. Vergelijk gewijzigde productieprocessen eerst op dezelfde referentieset en een ongeziene controleset.

## 9. Versies, relaties, en volledige herleidbaarheid

Bronbestanden blijven ongewijzigd of krijgen een nieuwe snapshot. Nieuwe inhoud krijgt herkomsttype (bron, afgeleid, synthetisch, handmatig, gemengd), exacte bronaanduiding waar relevant, afleidingsreden en revisie. Bewaar verschillen en conflicterende interpretaties. Een afgeleide bewering blijft een afleiding.

Gebruik aparte recordidentiteiten voor algemene kennis en specifieke toepassing. Bewaar relaties met eigen identiteit, richting, toepassingsvoorwaarden, reden, herkomst en beoordelingsstatus. De parent-childindeling is geen inhoudelijke afhankelijkheidsketen. Een relatie kan meerdere contexten en alternatieven hebben. Verwijzingen in een overdraagbare release moeten lokaal oplosbaar zijn, inclusief de definities van gebruikte waarden.

Gelijke teksten zijn nog geen gelijke betekenis. Samenvoegen gebeurt alleen na inhoudelijke vergelijking; oude IDs blijven als bronverwijzing of opvolgingsrelatie beschikbaar. Ontbrekende of betwiste informatie wordt niet gewist om aantallen te verbeteren.

## 10. Overdracht aan een andere landelijke partij

Lever de zelfstandige kennis los van bronarchief en technische constructie uit. Een overdraagbaar pakket bevat het masterregister, begrippen en classificaties, record- en relatiegegevens, profielen, bronverwijzingen, versie- en rechteninformatie, dekkingsregister en kwaliteitsstatussen. Gebruik open, gedocumenteerde gegevensformaten met vaste identifiers. JSON/JSONL plus leesbare documentatie is een startkeuze; een ontvanger moet naar een eigen opslagvorm kunnen importeren. Afgeleide indexen mogen opnieuw worden opgebouwd. Een concrete databanktechnologie, model of framework is geen inhoudelijke voorwaarde.

Een acceptatieproef voor overdracht:
- geef de ontvanger alleen de zelfstandige uitlevering en documentatie, niet onze bronapplicaties of historische rubric- en commandbibliotheek;
- laat de ontvanger een doel, succescriterium, misconceptie, diagnostische vraag, antwoordpatroon, herstelpatroon, werkvorm en exit ticket vinden en de onderlinge samenhang begrijpen;
- laat dezelfde kennis in een onderwijscontext zonder AI gebruiken en in een zelfgekozen opslagvorm importeren;
- laat alle vereiste definities, relaties, bronidentiteiten en versie-informatie lokaal oplossen;
- controleer dat optionele AI-inhoud los beschikbaar blijft, zonder standaardbeperking op andere inhoud.

Zonder geslaagde proef spreken we van een ontwerp voor onafhankelijke overdracht, niet van bewezen overdraagbaarheid.

## 11. Fases en eerstvolgende werkzaamheden

| Fase | Resultaat | Besluit of controle |
| --- | --- | --- |
| A. Broninventarisatie en behoud | Alle aangetroffen relevante bronnen geregistreerd, volledige bronversies waar toegestaan, brondekking inzichtelijk. | Geen stilzwijgende selectie; bekende ontbrekende bronnen en rechtenstatus zichtbaar. |
| B. Landelijke inventaris en inhoudscontracten | Versiegebonden curriculumregister, toepasbaarheidsmatrix, uitgewerkte profielen voor actieve recordtypen, referentieset. | Minimaal voldoende vak- en profielvariatie; goedkeuring van inhoudelijke minimumeisen. |
| C. Eerste gecontroleerde inhoudsbatches | Algemene didactische kennis en meerdere complete doelcontexten, niet één geïsoleerde toepassing. | Volledige batchcontroles, vergelijking met referenties, herstel en eerste overdrachtsproef. |
| D. Herhaalbare uitbreiding | Systematische vulling van openstaande doelcontexten en families; bronextractie en generatie blijven samenlopen. | Dezelfde profielen, meting per batch en geen onverklaarde kwaliteitsdaling. |
| E. Landelijke release en onderhoud | Versioneerbare, zelfstandig bruikbare kennisverzamelingen en transparante dekking. | Rechten, inhoudelijke status, importproef en onderhoudsprocedure aantoonbaar. |

De eerste broncollecties uit PR #7 zijn een bronarchief en zoekregister, geen gevalideerde vulling van het zelfstandige product. Gebruik die rijkdom volledig bij B en C, zonder de historische toepassingsregels automatisch als eisen over te nemen.

De huidige stap legt dit plan, de conceptprofielen en de toelatingsafspraken vast. De automatische controles, inhoudelijk beoordeelde referentieset, landelijke curriculumnoemer, batchproductie en daadwerkelijke overdrachtsproef moeten nog worden uitgevoerd. Geen nieuwe technische architectuur gekozen; de technische uitwerking blijft in [engineering](engineering/README.md).
