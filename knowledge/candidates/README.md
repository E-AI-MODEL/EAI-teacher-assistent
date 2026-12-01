# Kandidaatkennis

De proefbundels bevatten zelfstandige uitwerkingen volgens het masterregister. De broncollecties blijven afzonderlijk behouden. De gegevens zijn niet toegelaten tot een definitieve kennisbank.

| Proef | Inhoud | Gegevens en herkomst |
| --- | --- | --- |
| 001 | Tien algemene didactische records over kennis ophalen, feedback, herstel en ondersteuningsafbouw; acht relaties. | [Records](pilot-general-001.json) · [Manifest](pilot-general-001.manifest.json) |
| Vakinhoudelijk 001 | 61 records en 56 relaties over rekenen en schrijven, inclusief bronverwerking. | [Bundels en bronnotities](production-001/README.md) |
| Vakinhoudelijk 002 | 93 records en 109 relaties over twee afgebakende vakonderwerpen: breuken, procenten en verhoudingen, en doelgericht schrijven. | [Uitleg, gegevens en controle](production-pilot-002/README.md) |

Proef 001 gebruikt negen oorspronkelijke proefmappings. Beide vakinhoudelijke proeven gebruiken het uitgebreide kandidaatregister. De [vergelijking](COMPARISON.md) beschrijft overlap en aanvullende inhoud; de opgeslagen aantallen zijn geen unieke kennisobjecten. Historische codes zijn geen gebruiksvoorwaarde. De proeven hebben een begrensd bronbereik; het aantal records zegt niets over bewezen didactische kwaliteit of landelijke dekking.

## Uitvoerbare controle

Voer vanaf de map `knowledge/` uit:

```sh
python3 engineering/validation/validate.py candidates/pilot-general-001.json
python3 engineering/validation/validate.py candidates/production-001/production-001-wi.json --extended
python3 engineering/validation/validate.py candidates/production-001/production-001-nl.json --extended
python3 engineering/validation/validate.py candidates/production-pilot-002/wi.json --extended
python3 engineering/validation/validate.py candidates/production-pilot-002/nl.json --extended
python3 -m unittest discover -s engineering/validation -p 'test_*.py' -v
```

De validator controleert onder meer verplichte en voorwaardelijke velden, profielversies, bronnen, lokale verwijzingen en relatievoorwaarden. De uitgebreide variant ondersteunt alle versiegebonden kandidaatcontracten. Een geslaagde controle laat geen records toe tot een definitieve kennisbank.

[Masterregister](../register/MASTER.md) · [Kennisbank](../README.md) · [Productiemethode](../research/PRODUCTION-METHOD.md)
