# Eerste zelfstandige kennisrecords

[Proefbatch 001](pilot-general-001.json) bevat tien zelfstandig leesbare didactische kennisrecords over kennis ophalen, feedback afwegen en verwerken, herstel en ondersteuningsafbouw. [Batchmanifest](pilot-general-001.manifest.json) bevat herkomst, profielen, resultaten en beperkingen. Alle vereiste betekenissen en inhoudelijke stappen staan in de records zelf. Historische codes zijn optionele bronaliases, geen gebruiksvoorwaarde. De broncollecties blijven afzonderlijk behouden.

Deze proef gebruikt negen actieve recordtypen uit zeven contractgroepen. De overige typen blijven in het masterregister. De proef is geen landelijke curriculumdekking en geen vrijgave van definitief beoordeelde kennis.

## Uitvoerbare controle

Vanaf de map `knowledge/`:

```sh
python engineering/validation/validate.py candidates/pilot-general-001.json
python -m unittest discover -s engineering/validation -p 'test_*.py' -v
```

De validator controleert structuur en bekende opvulwoorden, profielversies, actieve typekoppelingen, bron-ID's, indexwaarden, lokale verwijzingen, richting van drie relaties en verplichte voorwaarden. Hij laat geen release toe. De inhoudelijke beoordeling, verdere generatie en kwaliteitsbaseline volgen afzonderlijk. Het manifest maakt onderscheid tussen lokaal uitgevoerde synthetische regressies en de afzonderlijke structurele controle van de werkelijke proefdata.
