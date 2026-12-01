# Onafhankelijke VO-kennisbank

De kennisbank is bedoeld voor alle Nederlandse VO-schoolsoorten, leerwegen, leerjaren, vakken, profielen, beroepsgerichte programma's en curriculumversies. Zij legt ook kleine kenniselementen en afzonderlijke menselijke handelingen vast. De volledige landelijke inhoud is nog niet opgebouwd.

[Projectoverzicht](../README.md) · [Onafhankelijk Didactisch Framework](framework/README.md)

## Structuur en inhoud

| Onderdeel | Wat is vastgelegd? |
| --- | --- |
| [Masterregister](register/MASTER.md) | 14 families, 79 hoofdgroepen en 444 onderliggende categorieën: 337 recordtypen, 56 facetten, 18 relatiecategorieën en 33 veldcategorieën. |
| [Relaties](register/relations.json) en [indexen](register/classifications-and-indexes.json) | 66 relatietypen en 82 indexdimensies; 20 historische signaalkandidaten. |
| [Contracten](register/record-contracts.json) en [aanvulling](register/record-contracts-addendum.json) | 23 oorspronkelijke en 29 aanvullende contracten voor inhoudelijke velden en voorwaarden. |
| [Type- en profielstatus](register/record-type-profile-status.json) | Versiegebonden kandidaatmapping voor alle 337 recordtypen. Geen algemene productieactivatie. |

Het framework is een zelfstandige beschrijving van deze structuur. De kennisbank gebruikt dezelfde bestanden, zonder een tweede taxonomie. EAI, Teacher Assistant en andere applicaties zijn geen voorwaarde om de gegevens te gebruiken.

## Bronarchief

De [collectie-index](register/collection-index.json) en [bronindex](register/source-index.json) verbinden zes broncollecties met 88 bronidentiteiten bij de laatste integratie. De aantallen beschrijven de bronregistratie; ze zijn geen telling van unieke, beoordeelde kennisobjecten.

- [Curriculum](curriculum/README.md): wettelijke bronversies, overgangsrecht, vernieuwde doelen, bovenbouw en beroepsgerichte keuzevakken. De feitelijke schoolkeuze en cohorttoepassing blijven afzonderlijk.
- [Eerste inhoudelijke broncollectie](data/README.md): tien volledig bewaarde historische JSON-bronnen met 881 geïndexeerde bronrecords.
- [Integratie en openstaande controles](register/INTEGRATION.md): bronherkomst, historische vindplaatsen en contractbeslissingen.

Bronbestanden blijven in hun oorspronkelijke versie beschikbaar. De index maakt ze vindbaar; een bronvermelding is geen goedkeuring van de inhoud.

## Eerste uitwerkingen

| Proef | Kandidaat-records | Relaties |
| --- | ---: | ---: |
| [Algemene didactische kennis](candidates/pilot-general-001.json) | 10 | 8 |
| [Productieproef 001: rekenen en schrijven](candidates/production-001/README.md) | 61 | 56 |
| [Productieproef 002: rekenen](candidates/production-pilot-002/README.md) | 47 | 53 |
| [Productieproef 002: schrijven](candidates/production-pilot-002/README.md) | 46 | 56 |
| Opgeslagen kandidaten, inclusief overlap | 164 | 173 |

Dit zijn afzonderlijke kandidaat-records en relatievoorstellen, geen telling van unieke of gevalideerde kennis. Beide vakinhoudelijke proeven omvatten twee begrensde onderwerpen en gebruiken alle 14 families. Ze zijn deels overlappend; zie de [vergelijking](candidates/COMPARISON.md). Er zijn nog geen definitief toegelaten records.

[Proefbundels, manifesten en controles](candidates/README.md)

## Opbouw en kwaliteit

De [visie](VISION.md), het [vulplan](PLAN-VAN-AANPAK.md) en de [productiemethode](research/PRODUCTION-METHOD.md) beschrijven hoe bronnen en zelfstandige kennis uit elkaar worden gehouden. De [productie-instructies](research/PRODUCTION-INSTRUCTIONS.md) leggen vast hoe de inhoud wordt uitgewerkt en gecontroleerd. De [technische inrichting](engineering/README.md) bevat hulpmiddelen voor structurele controle en export.

Bij de vorige bronintegratie wachtten 731 bronlocators op inhoudelijke beoordeling en 449 historische bestandspaden op verdere classificatie. Ook 42 curriculumvergelijkingsrelaties zijn nog kandidaten. Deze proef verandert die werkvoorraad niet.

Onafhankelijke inhoudelijke beoordeling, verdere bronnormalisatie, volledige landelijke dekking en externe hergebruikrechten blijven open. Zie [bronbehoud](research/SOURCE-PRESERVATION.md) voor de afspraken over herkomst en volledigheid.
