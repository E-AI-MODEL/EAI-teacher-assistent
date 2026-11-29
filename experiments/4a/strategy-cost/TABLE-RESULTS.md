# Directe tabel: aanvullende tegenproef

29 november 2026. Protocol vooraf bevroren in 69f14b0ebe117e40530219a99e91c2b46b6ed1d8. Zelfde 18 reeksen en onafhankelijke verwachte uitkomsten als de eerste kostenproef, vier armen. **72/72 arm-reekscombinaties geslaagd; 17.280 aanvragen voor de harde controles, 622.080 getimede aanvragen.** Inclusief opbouw van de tabel bij eerste gebruik en bij iedere beleidsrevisie. Geen I/O, geen echte inferentie.

Medianen in nanoseconden per aanvraag:
| Regels / invoer | index direct | index relevant | tabel direct | tabel relevant |
|---|---:|---:|---:|---:|
| 8 stable | 883 | 712 | 402 | 579 |
| 8 noise | 884 | 764 | 395 | 580 |
| 8 periodic | 970 | 728 | 492 | 568 |
| 8 churn | 922 | 1079 | 411 | 571 |
| 8 boundaries | 818 | 683 | 413 | 578 |
| 8 interleaved | 897 | 768 | 470 | 652 |
| 64 stable | 887 | 715 | 493 | 682 |
| 64 noise | 893 | 741 | 522 | 690 |
| 64 periodic | 892 | 744 | 490 | 676 |
| 64 churn | 949 | 1193 | 501 | 696 |
| 64 boundaries | 859 | 761 | 801 | 967 |
| 64 interleaved | 965 | 752 | 508 | 671 |
| 512 stable | 1022 | 875 | 1360 | 1520 |
| 512 noise | 1011 | 889 | 1312 | 1482 |
| 512 periodic | 994 | 836 | 1280 | 1475 |
| 512 churn | 1003 | 1234 | 1315 | 1534 |
| 512 boundaries | 1272 | 1096 | 4241 | 4268 |
| 512 interleaved | 990 | 902 | 1299 | 1553 |

De directe tabel is volgens medianen sneller dan de directe kind-index in 12/18 reeksen, en sneller dan de kind-index met cache in 11/18. Cache bovenop de directe tabel is in 18/18 medianen trager dan de directe tabel (verschil 0,6–46,8%); geen claim dat ieder gepaard blok trager was of dat het verschil statistisch significant is. Bij 512 regels is de directe tabel in deze korte reeksen trager, mede door opbouwkosten. De afzonderlijke buildduur is niet gemeten; het oorzakelijk aandeel daarvan is niet gekwantificeerd. Een reeds gecompileerde tabel die over langere sessies wordt hergebruikt is nog niet getest. De test gebruikt kleine, volledig bekende, discrete inputs en synthetische regels, geen realistische taakselectie uit tekst. Dit is geen bewijs dat tabellen altijd sneller zijn, dat strategiehergebruik overbodig is, of dat minder beoordelingen tokens besparen.

**Technische vervolgbeslissing, nog geen architectuurkeuze:** vergelijk eerst de goedkoopste directe representatie voor een concrete regel/strategie met hergebruik. Meet bij een stabiel, versiegebonden compileerbaar beslisprobleem ook de levensduur van de gecompileerde tabel en de kosten van revisies. Alleen bij werkelijk duurdere beslissingen en voldoende hergebruik kan de cache toegevoegde waarde hebben. De precieze afhankelijkheden moeten bekend en volledig zijn. De eerder geteste autorisatie- en afleverroute blijft onveranderd.

Samen met de eerste proef: 162/162 arm-reekscombinaties, 38.880 aangeboden aanvragen in de harde vergelijkingen en 1.399.680 getimede aanvragen, herhaald op dezelfde 4.320 fixture-aanvragen, geen onafhankelijke steekproeven. Beide codebestanden en alle ruwe timingblokken behouden. Geen merge. Afzonderlijke review PR #4 is nog niet afgerond.

Reproduceer vanuit deze map: python benchmark.py; python table_compare.py. Aanvullende bronblob 881cf550ee4e3286a31f1d178c95b4074f47cad1. Gecomprimeerde volledige aanvullende meetgegevens: bdb9ca61163373889a4f83e53e8817230e8dcd70; uitgepakt JSON SHA-256 3ee6700d9b95728db72c75f618ed0384c8ab641b2339f130df4e347520846465. Geen echte provider, betaalde CI, productiearchitectuur- of leerclaim.
