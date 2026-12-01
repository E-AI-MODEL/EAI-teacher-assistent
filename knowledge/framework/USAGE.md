# Gebruik van het didactische framework

Versie 0.1.0-candidate. Dit document legt gebruiksafspraken vast, geen nieuwe taxonomie, nieuw didactisch model of verplichte onderwijsroute. De bestaande registerdefinities en contracten blijven leidend.

## Vier afzonderlijke gebruiksvormen

| Gebruik | Invoer | Uitvoer | Wat het niet vaststelt |
| --- | --- | --- | --- |
| Beschrijven | Begrippen, bron, doel, actor, context | Kennisrecords, classificaties, gekwalificeerde relaties | Dat de beschreven aanpak effectief is |
| Ontwerpen | Beoogde kennis/handeling, context, voorkennis voor zover bekend, passende bronnen | Mogelijke onderwijsroutes, taken, ondersteuning, criteria en voorwaarden | Dat een route voor iedereen geschikt is |
| Diagnosticeren en bijstellen | Werkelijke respons, observatie, taak, hulpcondities, beschikbare alternatieve verklaringen | Mogelijke interpretaties, onderscheidende vraag of vervolgtaak, conditioneel passende interventie | Dat een signaal een bewezen diagnose is |
| Beoordelen en onderzoeken | Werkelijke prestatie, criterium, omstandigheden en herkomst | Begrensde beoordeling en eventuele behoefte aan aanvullend bewijs | Dat correcte ondersteunde uitvoering zelfstandig leren, retentie of transfer bewijst |

De gebruiker mag iedere vorm afzonderlijk toepassen. Een docent hoeft niet alle families of velden in een lesformulier in te vullen. Voor een kennisrecord gelden de bestaande profielvoorwaarden. Een beschrijving van een les of model is niet automatisch een kennisrecord, een gevalideerde observatie of een bewezen regel.

## Gebruik met eigen inhoud

- Kies een relevante doelcontext; onderscheid gegeven doel, afgeleid doel en zelfgekozen doel. Bewaar bronversie en actor waar relevant. Een schooldoel is niet automatisch een leerlingcriterium.
- Beschrijf betekenis en handelingen onafhankelijk van uitvoeringssoftware. Splits microkennis, microhandeling, microbeslissing en microstap. Leg noodzakelijke voorkennis alleen vast waar die voor de betreffende uitvoering onderbouwd is.
- Kies passende recordtypen en raadpleeg het volledige toepasselijke profiel en de typegebonden acceptatie- en afkeurgrens. Voeg gewone definities, concrete inhoud, relevante context, herkomst, revisie, rechtenstatus en kwaliteitsstatus toe. Gebruik geen velden uitsluitend om de indruk van volledigheid te wekken.
- Leg inhoudelijke relaties vast met bestaande predicates, richting, relevante voorwaarden en herkomst. Gebruik classificaties uitsluitend als beschrijvingen of zoekingangen. Hergebruik hetzelfde record bij dezelfde betekenis; contextverschillen krijgen gekwalificeerde relaties of een gemotiveerde variant.
- Houd onbekende informatie, ontbrekende inhoud en gemotiveerde niet-toepasselijkheid apart. De frameworkdefinities bepalen geen persoonlijke diagnose, didactische voorkeur, leerjaar, tempo, norm of route zonder onderbouwing.
- Vergelijk bij een interventie meerdere geldige routes waar relevant. Benoem aanleiding, voorwaarden, uitvoering, grenzen, vervolgobservatie en stop-/heroverwegingsmoment. Ondersteuning kan tijdelijk een handeling overnemen, maar een claim over de eigen uitvoering vereist passend bewijs.
- Registreer beoordeling en onderbouwing voor de exacte claim. Scheid structurele controle, vakinhoudelijke beoordeling, didactische passendheid, bewijs en rechten. Markeer niet uitgevoerde controles niet als geslaagd.

## Neutrale voorbeeldketen

Dit is een abstracte leesroute door bestaande relaties, geen nieuwe beslisboom en geen gevulde kennisbank. De werkelijke typen en profielvoorwaarden worden per geval gekozen.

```text
afgeleid doel  --targets_action-----------> menselijke handeling
afgeleid doel  --has_success_criterion----> succescriterium
taak           --assesses-----------------> succescriterium
taak           --has_response_pattern-----> mogelijk antwoordpatroon
antwoordpatroon --may_indicate------------> verklaringshypothese
vervolgvraag   --investigates-------------> verklaringshypothese
interventie    --addresses----------------> behoefte
interventie    --has_followup_criterion---> vervolgcriterium
```

Een afnemer kan een keten gedeeltelijk gebruiken, meerdere routes naast elkaar bewaren of een alternatief voor een interventie beschrijven. De volgorde in een diagram dwingt geen volgorde in onderwijs af. Een antwoordpatroon kan verschillende oorzaken hebben. Een vervolgcriterium is nog geen uitgevoerde beoordeling. Pas bij werkelijke passende observatie of prestatie kan een begrensde conclusie worden onderbouwd.

## Beslisruimte en onzekerheid

Het framework levert een taal, inhoudscontracten en voorwaarden voor het formuleren en toetsen van onderwijsbeslissingen. Het levert nog geen gevalideerde regelengine die een unieke interventie kiest. De gebruiker beoordeelt het doel, beschikbare bewijs, context, alternatieven en professionele ruimte. Een afnemer kan eigen beslisregels toevoegen als apart gebruiksprofiel, met herkomst, voorwaarden, begrenzing en beoordeling; hij mag de bestaande betekenis niet stilzwijgend vervangen of zijn regels presenteren als onderdeel van het masterregister. Geen historisch EAI-label, score of slashcommand is vereist. AI is optioneel, net als andere hulpmiddelen.

## Onafhankelijke overname

De ontvanger krijgt de exacte definitiebestanden, manifest, gebruiksinstructies, kwaliteitsafspraken en optionele controlesoftware. De machineleesbare definitiebestanden zijn ook zonder Python of internet toegankelijk. Voor de kennisbank zelf zijn bronrecords, inhoud en rechten apart nodig; de frameworkexport hoeft die niet te bevatten. Bronverwijzingen in ontwerpherkomst zijn transparantie over de voorgeschiedenis, geen verplichte runtime-invoer. Een nieuw profiel of gewijzigde registerbetekenis vraagt versionering en expliciete beoordeling, geen lokale kopie van een gewijzigde mastertaxonomie.

De huidige export is een kandidaat-ontwerp. Of een andere partij de definities zonder mondelinge toelichting consequent toepast, moet nog worden aangetoond.
