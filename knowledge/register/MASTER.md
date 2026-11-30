# Masterregister v0.2

De JSON-bestanden zijn de leidende kandidaat-taxonomie. Families groeperen kennis; parents zijn inhoudelijke hoofdgroepen; children zijn nauwkeuriger categorieën. Een child kan een recordtype, facetwaarde, relatietype of veld zijn. De aanduiding role houdt deze vier zaken uit elkaar. Een record is een concrete inhoudelijke invulling, niet de categorienaam. Identifiers zijn blijvend; bij wijziging van betekenis wordt een opvolger met herkomst geregistreerd. De taxonomische route is niet hetzelfde als een inhoudelijke relatie.

| Family | Betekenis |
|---|---|
| F01 | Onderwijscontext en curriculum |
| F02 | Vakinhoudelijke kennis |
| F03 | Menselijke vaardigheden en handelingen |
| F04 | Leerdoelen en succescriteria |
| F05 | Voorkennis en leerontwikkeling |
| F06 | Didactische modellen en principes |
| F07 | Instructie, werkvormen en verwerking |
| F08 | Vragen en opdrachten, inclusief exit tickets |
| F09 | Diagnostiek, observaties, misconcepties en flags |
| F10 | Feedback, interventies, fixes, commands, scaffolding en afbouw |
| F11 | Toetsing, beoordeling en bewijs |
| F12 | Zelfregulatie, metacognitie en pedagogiek |
| F13 | Handelingsverdeling en onderwijsconfiguraties |
| F14 | Begrippen, onderbouwing en herkomst |

## Leesbare en machineleesbare betekenis
De [eerste zeven families](families-01-07.json) en [laatste zeven families](families-08-14.json) geven per family, parent en child een definitie. [Classificaties](classifications-and-indexes.json) leveren meerdere onafhankelijke zoekdimensies. [Relaties](relations.json) beschrijven richting, betekenis, inverse leesrichting, contextvoorwaarden en voorlopige domein- en bereikgroepen. [Recordcontracten](record-contracts.json) specificeren de minimale inhoud van belangrijke kennissoorten.

Een taak kan als checkvraag én exit ticket dienen; de didactische toepassing krijgt een afzonderlijke contextkoppeling. Een algemene fix kan aan meerdere misconcepties, signalen en doelen gekoppeld worden. Een microhandeling kan bij het ene doel voorkennis zijn, bij een ander doel de beoogde handeling. Sla kennis niet opnieuw op uitsluitend vanwege vak, schoolsoort of leerjaar. Deel alleen identiteit bij werkelijk gelijkwaardige betekenis en voorwaarden.

Alle relaties kunnen meerdere bronnen of contexten hebben. Verschillende relaties tussen dezelfde records zijn mogelijk. Vermijd cirkels in subtype- en onderdeelstructuren binnen dezelfde afbakening; recursieve en wederkerige inhoudelijke verbanden kunnen wel relevant zijn. Gebruik geen algemene transitiviteit voor voorkennis, equivalentie of didactische werking.

## Status
Kandidaat-masterregister. De onderliggende definities zijn ontwerptekst; verdere bronextractie, semantische review, rechtencontrole en concrete invulling volgen. Geen claim dat alle 444 categorieën afzonderlijke databaseschema's nodig hebben. Nog geen definitieve opslagarchitectuur.
