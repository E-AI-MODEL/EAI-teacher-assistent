# Gezamenlijke integratie van de kennisbank

Kandidaatversie 0.2.0-candidate, 30 november 2026. Zie de actuele contractbeslissing hieronder; eerdere reviewsecties documenteren de historische werkwijze. Gebaseerd op de volledig gecontroleerde combinatie van PR's #7–12 (commit `f30c2c2c13d388fd8bbfffc1fd873ea41d8e5d0f`). Het oorspronkelijke masterregister v0.2, de zes registerbestanden, alle bestaande bronbestanden en de technische Teacher Assistant-lijn blijven ongewijzigd.

## Leesroute

- [Collectie-index](collection-index.json): alle zes verzamelingen, hun bronmanifesten, indexen en afzonderlijke teleenheden.
- [Bronindex](source-index.json): 88 bronidentiteiten en vijf expliciete aliassen van de proefbatch. Rechten blijven brongebonden.
- [Recordcategorieën en profielstatus](record-type-profile-status.json): alle 337 recordcategorieën. Negen mappings zijn uitsluitend actief in de bestaande proef; voor alle 337 recordcategorieën is een expliciet kandidaatprofiel uitgewerkt. Alle 337 categorieën hebben inmiddels een aangewezen inhoudelijk contract voor kandidaatopbouw; inhoudelijke beoordeling en productievrijgave blijven afzonderlijk. Geen productieactivatie.
- [Curriculumkoppelingen](curriculum-taxonomy-links.json): 238 doelrecords met bestaande taxonomie-ID's, 42 kandidaatrelaties met behoud van oorspronkelijke relationele betekenis en scope. Geen automatische equivalentie.
- [Bronlocatorindex](source-locator-taxonomy-index.json): alle 814 bestaande locators, met bronstructuurgebonden zoekroute (475 parent, 256 family) of historische bronstatus met onderwerpzoekroute (83). Geen automatische semantische indeling.
- [Gezamenlijke curriculumbronnen](../curriculum/sources.json), [edities](../curriculum/views.json), [dekking](../curriculum/coverage.json) en [bovenbouwdekking](../curriculum/upper-secondary/coverage.json).

## Grenzen en vervolg

Een bronlocator, bronsectie, taxonomisch recordtype, kandidaatkennisrecord en toegelaten kennisrecord zijn verschillende dingen. Geen broninhoud verwijderen of stilzwijgend samenvoegen. Geen historische EAI-classificaties, scores, AI-configuraties of softwarevereisten als verplichte voorwaarden voor de onafhankelijke kennisbank.

Deze integratie is niet gereed voor productie. De 328 andere categorieën hebben nu uitgewerkte kandidaatcontracten; productie vereist inhoudelijke beoordeling van daadwerkelijke records en toelatingsvalidatie. Alle bronroutes moeten semantisch worden beoordeeld; gemengde of modelgebonden bronlocators worden niet geforceerd als zelfstandig kennisrecord ingedeeld. De historische curriculumdatasets en ruwe bovenbouw- en keuzevaksecties vragen doelnormalisatie; de versiegebonden wettelijke status en cohorttoepasselijkheid blijven afzonderlijk. De 42 vergelijkingsrelaties blijven auteurkandidaten. Onafhankelijke review, bronrechten voor landelijke uitlevering, referentiesets en overdrachtsproef ontbreken. Geen nieuwe losse importbatches vóór beoordeling van de aansluiting.

## Uitwerking recordcategorieën

[Type-profielkandidaten](type-profile-candidates.json) koppelt alle 337 recordcategorieën aan een inhoudelijk profiel met reden, concrete aanvullende velddefinities waar nodig en typegrenzen. 161 categorieën hebben een bestaand kwaliteitsprofiel als kandidaat; 176 categorieën verwijzen naar 29 [aanvullende kandidaatprofielen](supplementary-quality-profiles.json). Deze voorstellen lossen geen contractgaten op door stilzwijgende toevoeging van contractgroepen. Beoordeling bepaalt welke aanvullingen binnen de 23 vastgelegde groepen passen. Geen kandidaat is geactiveerd; de negen bestaande proefmappings blijven intact. De 328 andere categorieën blijven geblokkeerd voor productie.

## Historische bronregels en relaties

[Bronbeoordeling van 83 locators](historical-source-review-083.json): alle vier oorspronkelijke bronbestanden gelezen en alle 83 verwijzingen opgelost. 56 modelrelaties (waaronder 25 gegenereerde spiegelrelaties), 15 modelregels, waarschuwingen en configuratieclaims, 10 interactieregels en 2 uitvoeringsrichtlijnen blijven volledig bewaard als historische broninhoud. Elk item heeft een onderwerpzoekroute en reden om de bronregel niet rechtstreeks te activeren. Geen algemene geldigheids-, effect- of juridische claim en geen nieuwe masterrelatie. De overige 731 routes wachten nog op inhoudelijke beoordeling per locator.

## Inhoudelijke onderscheidingen per recordtype

De vorige algemene acceptatiezin is voor alle 337 recordcategorieën vervangen door een concrete inhoudelijke toets en een concrete afkeurgrens. Die toetsen zijn terug te vinden bij de individuele type-ID's in [type-profielkandidaten](type-profile-candidates.json). Ze onderscheiden onder meer microkennis van microhandelingen, een antwoord van een procedure, een signaal van een diagnose, een voorbeeld van een taak, ondersteunde uitvoering van zelfstandigheid, en brondoelen van afgeleide doelen. Deze tekst is een auteursvoorstel, geen inhoudelijke goedkeuring van de profielen of van records. Geen generieke invultekst of vaste aantalsquota als kwaliteitscriterium. De 23 mastercontractgroepen en de negen bestaande proefmappings blijven ongemoeid.

## Toets aan de bestaande contracten

[Inhoudelijke contractreview](supplementary-contract-review.json) vergelijkt alle 29 aanvullende profielvoorstellen afzonderlijk met hun oorspronkelijke mastercontract. 11 zijn mogelijke specialisaties, 18 vragen expliciete beoordeling van een breder bereik. Geen daarvan is goedgekeurd. De review legt acht concrete openstaande contractkwesties en drie veldreparaties vast. Voor 21 combinaties van recordtype en voorwaardelijk veld is de waarde aantoonbaar noodzakelijk gemaakt in het voorstel, bijvoorbeeld modelaannames bij een simulatie en kwaliteitsdescriptoren bij een rubric. De oorspronkelijke profielen, mastercontracten en actieve proefmappings blijven intact. Geen nieuwe import of productieactivatie.

## Uitwerking van acht openstaande contractkwesties

[Contractbeslissingen](contract-decisions.json) legt per kwestie de concrete betekenis, een geldig voorbeeld, een afkeurvoorbeeld en de resterende controle vast. Vier uitwerkingen passen binnen de bestaande betekenis van doel-, taak- en relatiecontracten; vier betreffen veld- of serialisatievoorstellen die nog beoordeling vragen. De kandidaatmapping bevat expliciete herkomst van ontworpen doelen, een voorwaardelijke CE/SE-toewijzing met geblokkeerde juridische toepassing bij onbekende informatie, feitelijke onderzoeksuitkomsten en een vergelijking van alternatieve routes. Geen vrijgave: de 23 mastercontractgroepen, de negen bestaande proefmappings en de bestaande broninhoud zijn ongewijzigd. De elf specialisaties en achttien verbredingen wachten op een expliciete contractbeslissing.

## Afzonderlijke beoordeling van alle 29 aanvullende profielen

De [contractreview](supplementary-contract-review.json) bevat per voorstel een veld-voor-veldkoppeling of expliciet bereikgat voor iedere inhoudseis van de betreffende vaste mastercontractgroep, een concreet geldig en ongeldig ontwerpvoorbeeld en een beslissing. De herbeoordeling levert 4 mogelijke zelfstandige specialisaties (19 categorieën), 5 mogelijke gekoppelde componentprofielen (27 categorieën) en 20 contractbereikgaten (130 categorieën) op. Negen profielen zijn waar nodig aangescherpt. Algemene menselijke handelingen en feedup worden niet geforceerd onder een ongeschikt contract. Niets is verwijderd of geactiveerd. De 23 mastercontractgroepen blijven leidend. De auteurstoets is afgerond; expliciete beoordeling van contractkeuzes, daadwerkelijke ouderreferenties, semantische referentieset en onafhankelijke validatie blijven nodig.

## Actuele contractbeslissing: geen beperking tot 23 groepen

Het oorspronkelijke recordcontract vermeldt expliciet dat de 23 groepen een eerste inhoudelijke set vormen. De [contractaanvulling](record-contracts-addendum.json) legt 29 aanvullende, versiegebonden contracten vast voor 176 bestaande recordcategorieën. Samen met de oorspronkelijke contracten hebben alle 337 categorieën een expliciete mapping. De historische 130 bereikgaten zijn opgelost op contractontwerpniveau; de taxonomie, broninhoud, oorspronkelijke contracten en negen proefmappings blijven ongewijzigd. Algemene actorbijdragen, prestatiebeschrijvingen en herbruikbare beoordelingsstructuren kunnen zelfstandig worden beschreven; alleen werkelijke koppelingen vragen een ouderreferentie. De eerdere review blijft terugvindbaar maar is geen actuele contractblokkade. Een uitgewerkt contract is geen inhoudelijk goedgekeurd record. Productieactivatie blijft afzonderlijk.
