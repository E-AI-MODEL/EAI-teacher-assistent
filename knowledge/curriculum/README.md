# Curriculum: as-is en to-be

Peildatum 30 november 2026. Eerste broninventaris, nog geen landelijke dekking.

- [Weergaven en statusdimensies](views.json)
- [Bronnen en importstatus](sources.json)
- [Dekkingsregister](coverage.json)
- [Broncontrole](source-audit.json)
- [Oude wettelijke doelteksten](goals-baseline-2006.json): 58 doelen, waarvan 19 onder overgangsrecht en 39 huidige basis volgens de geraadpleegde wijziging.
- [Vernieuwde wettelijke doelteksten](goals-revised-2026.json): 17 kerndoelen, 38 subdoelen, waarvan 35 algemeen en 3 uitsluitend voor havo/vwo, plus 10 aanvullende havo/vwo-rijen.
- [Oorspronkelijke bronversies](source-versions/): drie volledige eigen curriculumdatasets en twee wettelijke HTML-fragmenten.

As-is toont de huidige wettelijke mogelijkheden, inclusief overgangsrecht. To-be toont vernieuwde en toekomstige programma's, ook wanneer een vernieuwd doel al in werking is. De feitelijke schoolkeuze blijft apart. Concepten zijn geen wet. Een doelnummer heeft alleen betekenis binnen zijn bronversie.

De 174 eerdere bronitems, 55 paden en 170 afgeleide nodes blijven integraal behouden. Oorspronkelijke labels blijven historische brondata. Vergelijk die met de actuele wettelijke tekst en SLO-versies voordat zij als actueel worden aangemerkt.

SLO OpenData is geïdentificeerd als primaire importbron voor verdere landelijke dekking. Programmatische JSON-toegang vraagt registratie. Bovenbouw, overige vernieuwde doelen, beroepsgerichte programma's, praktijkonderwijs en aanvullende doelsets zijn nog niet volledig geïmporteerd. Geen afhankelijkheid van een oorspronkelijke applicatie of eigen onderwijsmodel.

## Versievergelijking en toepasselijkheid

- [Toepasselijkheidscontract](applicability-contract.json): datumgrenzen, schoolkeuze per leergebied, juridische status, gebied, cohort en examenjaar. Geen stille aanname van een schoolkeuze.
- [Vergelijkingsrelaties](crosswalk-relations.json): definities van richting, overlap, scope en groepsveranderingen.
- [Eerste vergelijking 2006-2026](crosswalk-2006-2026.json): 42 afgebakende kandidaat-koppelingen tussen de 19 oude doelen en 21 nieuwe subdoelen. Alle 38 nieuwe subdoelen hebben een afzonderlijke vergelijkingsstatus. Geen automatische gelijkwaardigheid of overdracht.

Bij hercontrole van de oude wettelijke bijlage zijn vervolgparagrafen van 37, 38 en 43 alsnog aan de zoekrecords toegevoegd. De vijf doelen met regionale varianten hebben een afzonderlijke bronuitwerking voor Europees en Caribisch Nederland. Voor BES blijft actuele wettelijke verificatie apart nodig. De oorspronkelijke HTML is ongewijzigd.

Friese doelen volgen een eigen regionale verordening; de bron en ministeriële goedkeuringspublicatie staan nu in het bronregister. Volledige bijlage 2 en oudere Friese doelset volgen afzonderlijk.

## Uitgevoerde selectiecontrole

De platformonafhankelijke selectiefunctie staat in `knowledge/engineering/curriculum/selection.mjs`. De [testuitkomsten](selection-test-results.json) zijn gebaseerd op de werkelijk teruggelezen doelsets en 9 negatieve crosswalkmutaties. Herhaal in een eigen omgeving met `node knowledge/engineering/curriculum/test-selection.mjs`. De selectie is begrensd tot de beschreven bronmomentopname. Een scenario na de peildatum is uitdrukkelijk geen actuele juridische vaststelling. De code is een controle en voorbeeld van gegevensgebruik, geen vereiste voor de databank.

## Veroudering van relaties voorkomen

[Vergelijkingsmomentopname](crosswalk-version-lock.json) bewaart de precieze betekenisdragende invoer en vier bronblobhashes. De [uitgevoerde regressies](version-lock-test-results.json) toetsen wijzigingen van tekst (ook onder hetzelfde nummer), actor, niveau, aanvullende rijen, toepassingsregels en koppelingen. Herhaal met `node knowledge/engineering/curriculum/test-version-lock.mjs`. Een wijziging vraagt herbeoordeling. Een ongewijzigde kandidaatrelatie is nog altijd geen goedgekeurde kennisoverdracht. Dit is een controlehulpmiddel, niet een afhankelijkheid voor gebruik van de gegevens.

## Samengevoegde broncollecties

De bovenbouwregeling (117 bronsecties), wettelijke wijziging (19 bronsecties, 125 wiskunde-eindtermen) en beroepsgerichte keuzevakken (228 bronsecties) zijn nu gekoppeld via de [gezamenlijke bronindex](../register/source-index.json). De [curriculumtaxonomiekoppelingen](../register/curriculum-taxonomy-links.json) omvatten de geëxtraheerde doelen en kandidaatvergelijkingen. De editie `revised_2027` is geregistreerd, zonder automatische cohortselectie. De oorspronkelijke onderbouwselectie verandert niet. Normalisatie van overige doelen en landelijke dekking blijven open.
