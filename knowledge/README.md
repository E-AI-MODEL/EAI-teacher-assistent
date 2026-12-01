# Onafhankelijke didactische kennisbank voor het volledige VO

Versie 0.2.0-candidate. Ontwerpregister met bewaarde broncollecties en kandidaatdata, nog geen volledige of gevalideerde kennisbank.

## Doel
Alle Nederlandse VO-schoolsoorten, leerwegen, leerjaren, vakken, profielen, beroepsgerichte programma's en curriculumversies kunnen worden beschreven, tot op betekenisvol microniveau. De gebruiker heeft geen voorkennis van EAI, Teacher Assistant of andere applicaties nodig. De kennisbank is zelfstandig bruikbaar; Teacher Assistant kan later een consument zijn.

## Leesroute
- [Visie en grenzen](VISION.md)
- [Masterregister](register/MASTER.md)
- [Families 01-07](register/families-01-07.json)
- [Families 08-14](register/families-08-14.json)
- [Relaties](register/relations.json)
- [Classificaties en indexen](register/classifications-and-indexes.json)
- [Recordcontracten](register/record-contracts.json)
- [Bronextractie en behoud](research/SOURCE-PRESERVATION.md)
- [Technische inrichting](engineering/README.md)

De inhoudelijke taxonomie omvat 14 families, 79 parents, 444 children (337 recordcategorieën, 56 facets, 18 relatiecategorieën en 33 veldcategorieën), 66 relatietypen, 82 indexdimensies en 20 historische signaalkandidaten. Dit zijn aantallen ontwerpobjecten, geen aantallen gevulde kennisrecords. Het register is uitbreidbaar en de bronextractie is nog niet afgerond.

De bestaande technische onderzoekslijn en benchmarks van Teacher Assistant blijven onafhankelijk en ongewijzigd. Geen runtimekoppeling, architectuurkeuze of modelproef in deze wijziging.

## Inhoudelijke vulling

[Open de eerste volledige broncollecties](data/README.md). Tien integraal bewaarde JSON-bronnen en 881 geïndexeerde bronrecords. Historische versies zijn afzonderlijk herkenbaar; dit is nog geen volledige VO-dekking.

## Gezamenlijke leesroute na bronintegratie

[Integratie en openstaande controles](register/INTEGRATION.md), [collectie-index](register/collection-index.json), [gezamenlijke bronindex](register/source-index.json) en [recordcategorieën met profielstatus](register/record-type-profile-status.json). Het oorspronkelijke masterregister blijft leidend. Bronarchief, kandidaatdata en toegelaten kennis blijven afzonderlijk.

## Zelfstandig didactisch framework

Het [Onafhankelijk Didactisch Framework](framework/README.md) is afzonderlijk beschreven en als definitiepakket exporteerbaar. Het gebruikt exact hetzelfde masterregister, zonder de concrete kennis- en curriculumrecords. De inhoudelijke databank blijft volledig behouden. Beide zijn kandidaatproducten; structurele validatie is geen wetenschappelijke of praktische vrijgave.
