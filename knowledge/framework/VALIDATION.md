# Validatieplan voor het zelfstandige didactische framework

Versie 0.1.0-candidate. Dit plan onderscheidt ontwerpkwaliteit, technische overdraagbaarheid, vakoverstijgende betekenis, praktische bruikbaarheid en effect op leren. Een geslaagde technische proef geeft geen inhoudelijke of wetenschappelijke vrijgave. Geen totaalscore.

## Controleerbare export

De export gebruikt een expliciete bestandslijst uit het manifest en de bestaande registerbestanden, met vastgezette blobhashes. Alle 14 families en hun categorieën, 66 relaties, 82 indexdimensies, 52 contracten, 337 kandidaatprofielmappings en bestaande statussen blijven aanwezig. De oude contracten en negen proefmappings blijven intact. Er worden geen broncollecties, curriculumrecords, kandidaatbatches, modellen of applicaties meegenomen.

Automatische controles:
- Controleer de vastgezette hashes van alle oorspronkelijke bestanden.
- Controleer de aantallen per rol en de bestaande contractresolver, inclusief alle type-/profielverwijzingen.
- Maak een export in een lege map buiten de repository. Controleer het volledige bestandsbereik en de SHA-256 van elk geëxporteerd bestand; draai de bestaande resolver vanuit die export.
- Weiger een ontbrekend, gewijzigd of onverwacht bestand, een afwijkend manifest of een exportdoel dat al bestaat. Controleer negatieve gevallen apart.
- Behoud de status kandidaat; geen zelfcertificering van inhoud, externe rechten of productie.

Deze controles tonen bestandsintegriteit en bruikbaarheid van de meegeleverde structurele controle. Zij bewijzen niet de juistheid van alle relationele betekenissen, alle verwijzingen in ontwerphistorie of de praktische interpretatie van definities.

## Vakoverstijgende betekenisproef

Laat een onafhankelijke groep beoordelaars dezelfde definities op contrasterende onderwijsgevallen toepassen. Geef hen uitsluitend het framework plus een afzonderlijke neutrale casusbeschrijving, zonder oude EAI-regels of voorgestelde gewenste indeling. Cases bevatten echte of expliciet fictieve taak- en contextbeschrijvingen; fictieve cases zijn geen leerlingobservaties.

| Casustype | Te toetsen onderscheid |
| --- | --- |
| Rekenen en wiskunde | Begrip, formule, berekening, microbeslissing; conditionele voorkennis |
| Taal en argumentatie | Meerdere geldige antwoorden, onderbouwd criterium en strategie |
| Praktische/motorische uitvoering | Uitvoering versus uitleg, veiligheids- en contextvoorwaarden |
| Artistiek handelen | Proces versus product, intentie en meerdere geldige oplossingen |
| Sociaal handelen | Individuele versus gezamenlijke bijdrage, interpretatiegrenzen |
| School-/docentdoel | Actor, aanbod, professioneel handelen versus leerlingprestatie |
| Onderwijs met en zonder hulpmiddelen/AI | Zelfstandigheid, ondersteunde uitvoering en rolverdeling zonder verplichte configuratie |
| Diagnostiek, beoordeling en onderzoek | Mogelijke foutverklaring versus diagnose; passende bewijsclaim, behoud en transfer |

Werk minimaal twee gevallen per gekozen casustype uit als onafhankelijke eerste proef, met verschillende contexten. Dit is een voorgestelde ontwikkelproef, geen statistische garantie of landelijke volledigheidsclaim. Neem onderbouwde tegenvoorbeelden op, laat beoordelaars ontbrekende begrippen/relaties signaleren en registreer verschillen vóór overleg. Bij overlap of onduidelijke grenzen: wijs concrete categorie, profiel of relatie aan, maak het probleem reproduceerbaar en bewaar tegenlezingen; verander niets in de taxonomie zonder expliciete besluitvorming en migratieplan. Bereken overeenstemming uitsluitend op vergelijkbare benoemde keuzes, niet als algemene kwaliteitsscore. Leg per familie en profiel vast wat is getest, nog niet is getest of niet van toepassing is.

## Praktische overdrachtsproef

Een docent/onderwijsontwerper, onderzoeker en ontwikkelaar die niet aan het ontwerp deelnamen, ontvangen alleen de export en een taakbeschrijving. Zij moeten zelfstandig een passende categorie en profiel vinden, begrippen uitleggen, eigen inhoud vastleggen, relaties interpreteren, onzekerheid onderscheiden van niet-toepasselijkheid, en een kleine eigen kandidaatverzameling importeren of uitlezen. Laat ook een casus zonder AI volledig uitvoeren. Noteer benodigde uitleg, niet-oplosbare verwijzingen en fouten; verbeter documentatie en herhaal relevante proeven. Geen verplichte tool of programmeertaal voor handmatig gebruik.

## Didactische beslissingen en wetenschappelijke onderbouwing

Voor een claim over een specifieke didactische keuze moeten de context, doelhandeling, relevante voorkennis, alternatieven, voorwaarden, aanwijzingen voor werking en beperkingen worden onderbouwd. Een beschreven relatie of correct gevulde template is geen effectbewijs. Beoordeel wetenschappelijke onderbouwing per bewering, niet op grond van het aantal categorieën of de aanwezigheid van een bronveld.

Onderzoek praktisch gebruik eerst als begrijpelijkheid, bruikbaarheid en consistentie van beschrijving. Voor een effectclaim zijn vervolgens passende vergelijkingsopzetten, daadwerkelijke prestaties en een afgebakende uitkomst nodig. Meet zelfstandigheid, behoud op termijn en transfer alleen met daarvoor passende taken en condities; rapporteer ze los van lesproductkwaliteit, efficiëntie of tevredenheid. Geen uitspraak over algemene didactische superioriteit op basis van een ontwerpreview of softwaretest.

## Vrijgave

Vóór externe release: expliciete beoordeling van betekenissen en toepassingsgrenzen, zelfstandige overdrachtsproef, versionering en documentatie, en vastgestelde rechten voor de meegeleverde bestanden. Leg openstaande kwesties, uitgevoerde controles en beperkingen vast. Een toekomstige beslis- of aanbevelingslaag is een afzonderlijk voorstel met eigen bewijs en controles; die is niet vereist om het framework als beschrijvende taal te gebruiken.

Status: inhoudelijke en praktische proeven nog niet uitgevoerd. Dit plan stelt geen verplichte didactische methode, nieuwe EAI-classificatie of nieuwe productiegate vast. Bestaande G01–G05 blijven gelden voor de inhoudelijke kennisbank.
