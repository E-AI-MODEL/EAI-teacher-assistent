# Diagrammen bij de projectdocumentatie

| Diagram | Betekenis en bron |
| --- | --- |
| [Projectoverzicht](project-overzicht.svg) | De drie zelfstandige projectonderdelen, één masterregister en de mogelijke latere toepassing van de kennisbank. De aantallen komen uit de [proefbundels](../../knowledge/candidates/README.md). De onderbroken pijl is een mogelijke toekomstige koppeling, geen bestaande gegevensstroom. |
| [Kennisrelaties](kennisrelaties.svg) | Zes geselecteerde records en vijf relaties uit [wi.json](../../knowledge/candidates/production-pilot-002/wi.json). De SVG bevat de bijbehorende record-ID's en predicates. Geen echte leerlingrespons. |

De vormgeving volgt de principes van [Diagram Design](https://github.com/cathrynlavery/diagram-design): beperkte kleuren, rechte of haakse verbindingen, leesbare labels en geen decoratieve elementen zonder betekenis. De bestanden zijn zelfstandige SVG's zonder externe fonts, scripts of afbeeldingen. De [automatische controle](../../knowledge/engineering/validation/test_production_pilot_002.py) vergelijkt de getoonde recordverbindingen met de opgeslagen gegevens.

De [technische onderzoeksatlas](atlas/README.md) is afzonderlijk bewaard en heeft een eigen peildatum.
