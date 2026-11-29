# 4a.7 (proefnummer) | Strategie: kosten van hergebruik

Referentie: 363c85d8e4e0aee13b8b09123272f456b0039c50. Afzonderlijke technische microbenchmark, geen wijziging aan de runtime of eerdere proef. PR #4 blijft concept; Codex-review is niet afgerond. Geen echte inferentie, betaalde CI, productiearchitectuur of leerclaim.

## Vooraf vastgelegde proef

spec.json en fixture.json bevriezen de concrete invoer, alle regelsets en de uitkomsten. 3 regelgroottes (8, 64, 512 regels), 6 reeksen per grootte, 240 aanvragen per reeks. Stabiel, alleen ruis, veranderingen per vier beurten, elke beurt verandering, ongeldige/ingetrokken waarnemingen plus revisies, en afwisselende scopes/sessies. Per reeks dezelfde gegevens voor vijf armen:

- scan_direct: lineaire selectie, iedere geldige beurt.
- scan_relevant: dezelfde selectie met relevante wijzigingscontrole.
- index_direct: regels vooraf indexeren op kind, iedere geldige beurt selecteren.
- index_relevant: dezelfde index met relevante wijzigingscontrole.
- index_full_hash: dezelfde index met SHA-256 van de volledige canonieke input (ook ruis), als negatieve comparator voor onnodig brede invalidatie.

Regels zijn neutraal: exact kind en flag, hoogste toegestane drempel (threshold <= level), hoogste priority; unieke prioriteit binnen de passende regels. Retourneer status, regel-ID en route. Het fixture-oracle is algebraisch afgeleid uit de vaste constructie; nooit beschikbaar voor de beslisfunctie. Geen school- of EAI-inhoud. Alle armen valideren dezelfde velden en autoriseren actor/scope per aanvraag. DENY krijgt geen uitvoer of cacheverlenging; UNKNOWN levert geen selectie en wist de strategiecache. Relevante cache is per actor/scope/sessie, key omvat kind/level/flag en policy/source/anchor, negeert uitsluitend gevalideerde cue/noise; maximaal vijf geldige beslissingen per entry. Full hash omvat ook cue/noise. Index wordt binnen de gemeten uitvoering gebouwd bij eerste gebruik en iedere nieuwe policy-revisie; alle regelsets zijn vooraf geladen. De proef meet niet het verkrijgen van signalen uit tekst of modeloutput. Policy/source/anchor zijn vertrouwde, monotone revisies binnen een reeks; geen globale productieautorisatieclaim.

## Acceptatie en meting

Harde eis: alle 90 arm-reekscombinaties exact gelijk aan de 4.320 vooraf bepaalde uitkomsten per arm. Controleer werkelijke beslisfunctieaanroepen, cachehits, autorisaties, indexbuilds en regelinspecties apart van de timing. Tegenproef: laat level of policy weg uit cachekey; ten minste een fout moet aantoonbaar worden gedetecteerd, nooit als geldige arm tellen. Ook DENY en UNKNOWN moeten buiten selectie blijven. Geen uitkomst wijzigen na implementatie.

Timing: Python perf_counter_ns, end-to-end binnen deze strategiecomponent (validatie, autorisatie, inputprojectie/hash, cache, selectie, indexbuilds, uitkomst), geen I/O of fixtures laden; geen per-regel instrumentatie in timing; 2 warmup-blokken per arm, 9 gepaarde rondes met vaste gerandomiseerde armvolgorde (seed 4701), 4 onafhankelijke herstarts van de reeks per meting. Bewaar alle ruwe metingen, medianen en gepaarde snelheidsverhoudingen, plus spreiding. Geen outlierverwijdering, geen universele speedup. Vergelijk altijd ook de beste directe arm: minder functieaanroepen is geen netto tijdwinst. Geen acceptatiegrens voor snelheid; negatieve uitkomsten blijven staan. Geen echte inferentie, token- of kostenclaim. Resultaten lokaal, geen betaalde CI.

Dit is een vooraf bevroren voorstel voor een geïsoleerde proef; niet een bewezen productinstelling.
