# Technisch onderzoek Teacher Assistant

[Terug naar het projectoverzicht](../README.md)

Onderzoek naar een methodegebonden digitale assistent-leraar. Welke ondersteuning kan gewone software betrouwbaar geven? Voor welke taken is een taalmodel nodig? En wat betekent de gekozen taakverdeling voor de kwaliteit en kosten van hetzelfde gesprek?

## Vier vergelijkingshypothesen

| Variant | Uitvoering |
| --- | --- |
| A | Reguliere LLM-chatbot met vakinhoud, gesprekshistorie en didactische instructies. |
| B | Hetzelfde model met doelgerichte context, caching en passende antwoordlengte. |
| C | Hybride assistent met gecontroleerde hints, foutdetectie en beslisregels. Het model van B voert de resterende modeltaken uit. |
| D | De hybride route van C met zelfgehoste open-weight modellen voor de generatieve taken. |

De varianten delen lesfuncties, bevoegdheden, bronversies en kwaliteitscriteria. Het zijn te vergelijken hypothesen, geen architectuurkeuze. [Technische specificatie A–D](../research/TECHNISCHE-SPECIFICATIE.md).

## Mechanismen en vergelijkingsproeven

![Onderzoekshypothese: vooraf samenstellen en alleen inferentie waar nodig](illustraties/atlas/d12-combinatie.svg)

De [combinatiehypothese](../research/COMBINATIE-HYPOTHESE.md) maakt vier mechanismen afzonderlijk toetsbaar: vooraf compileren, strategiebehoud, experimentele regels en begrensde modeltaken. De [onderzoeksatlas](illustraties/atlas/README.md), [HTML-versie](illustraties/atlas/index.html) en [historische atlas](illustraties/atlas/ARCHIEF-V1.md) bevatten de bijbehorende diagrammen en bronregisters. De atlas documenteert het ontwerp van 27 november 2026.

![Onderzoeksindeling met tien sporen en vier terugkerende onderwerpen](illustraties/onderzoeksindeling.svg)

## Stand van zaken

Op 27 november 2026 is de afgebakende technische proef beschreven in het [startcontract](../benchmarks/4A-STARTCONTRACT.md) en het [herbeoordelingsbesluit](../research/FASE-3B-3C-BESLUIT.md).

De afzonderlijke [concept-PR #4](https://github.com/E-AI-MODEL/EAI-teacher-assistent/pull/4) rapporteert uitgevoerde neutrale stubproeven, waaronder de eerste 60 bevroren scenario's en strategieproeven. Deze code is nog niet gemerged naar main en de uitkomsten zijn niet onafhankelijk beoordeeld. Er is geen echte inferentie, modelkostenmeting, productie-authenticatie of leerlingmeting aangetoond. De [lokale lesproef Frans 2 havo](../experiments/french-havo2/README.md) leest de fasekaart uit de export van het zelfstandige Education Knowledge Framework. De kaart bepaalt per fase welke hulp is toegestaan. De proef gebruikt afgebakende waarnemingen, geen vrije leerlingtekst of taalmodel; er is geen live koppeling.

De [casusschets Frans](../curriculum/french-havo2/USE-CASE.md) beschrijft de bredere lesopzet. Rekenen in groep 7 is een kandidaat voor een volgende demonstratie. De definitieve model- en hostingkeuze, praktijkproeven, rechten en budget staan open.

De schaalberekening onderzoekt hypothetische aantallen van 70.000, 280.000 en 700.000 actieve leerlingen. Dit zijn geen vastgestelde gebruiksaantallen. De gekozen belasting, schoolpieken en aannames staan in het [schaalmodel](../benchmarks/SCHAALMODEL.md). Een eigen model heeft geen externe tokenfactuur, maar wel reken-, hosting- en beheerkosten. Er is geen gemeten besparing ten opzichte van Neon of een ander bestaand product.

## Documentatie en bronnen

| Onderwerp | Bestanden |
| --- | --- |
| Onderzoeksplan | [Plan v0.5](PLAN.md) · [Onderzoeksindeling](../research/ONDERZOEKSINDELING.md) · [Verdiepende verkenning](../research/VERKENNING.md) |
| Eisen en hergebruik | [Functionele vergelijking](../research/FUNCTIONELE-EISEN.md) · [Technische hergebruiksaudit](../research/TECHNIEKAUDIT.md) · [Rechten](../research/HERGEBRUIK.md) |
| Proeven | [Technische proeven](../benchmarks/TECHNISCHE-PROEVEN.md) · [Vergelijkingsprotocol](../benchmarks/PROTOCOL.md) · [Schaalmodel](../benchmarks/SCHAALMODEL.md) |
| Bronnen | [Bronnenregister ronde 01](../research/register/RONDE-01.md) · [Openbare afgeleide bronselectie](../research/register/public-repositories.json) · [Publieke bronnen over Neon](../research/neon/BRONNEN.md) |

Het onderzoek staat los van Neon. Interne gebruiksgegevens, architectuur en kosten zijn niet bekend.
