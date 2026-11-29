# 4a.7 | Eerste kostenproef (29 november 2026)

Bevroren fixture: 472188b88e177527a92b03c08f09fffeedafed2f. Python 3.13.5, Linux x86_64, lokale afgeschermde omgeving. 90/90 arm-reekscombinaties; 4.320 aangeboden aanvragen per arm, 21.600 in de instrumentele vergelijking en 777.600 getimede aanvragen (exclusief warmup en negatieve controles). 72 DENY/UNKNOWN per arm; 4.248 geldige beslissingen.

| Arm | Beoordelingen | Hits | Regelinspecties | Indexbuilds | Regelinspecties bij build |
|---|---:|---:|---:|---:|---:|
| scan_direct | 4248 | 0 | 826944 | 0 | 0 |
| scan_relevant | 1554 | 2694 | 302512 | 0 | 0 |
| index_direct | 4248 | 0 | 33984 | 27 | 5256 |
| index_relevant | 1554 | 2694 | 12432 | 27 | 5256 |
| index_full_hash | 2658 | 1590 | 21264 | 27 | 5256 |

Alle armen verrichten 4320 autorisatiechecks. Cachehergebruik reduceert beoordelingen met 63,4%, niet noodzakelijk totale verwerkingstijd.

Medianen in nanoseconden per aangeboden aanvraag, inclusief indexbuilds:
| Regels / invoer | scan direct | scan relevant | index direct | index relevant | index full hash |
|---|---:|---:|---:|---:|---:|
| 8 stable | 884 | 701 | 875 | 699 | 3262 |
| 8 noise | 878 | 700 | 875 | 705 | 3715 |
| 8 periodic | 886 | 730 | 889 | 779 | 3380 |
| 8 churn | 884 | 1063 | 890 | 1066 | 3797 |
| 8 boundaries | 813 | 684 | 842 | 694 | 3197 |
| 8 interleaved | 865 | 722 | 931 | 746 | 3840 |
| 64 stable | 1905 | 905 | 906 | 728 | 3482 |
| 64 noise | 1907 | 930 | 922 | 725 | 3737 |
| 64 periodic | 1910 | 972 | 905 | 737 | 3358 |
| 64 churn | 1913 | 2176 | 904 | 1138 | 3713 |
| 64 boundaries | 1758 | 914 | 876 | 731 | 3011 |
| 64 interleaved | 1887 | 996 | 902 | 739 | 3800 |
| 512 stable | 9794 | 2420 | 978 | 818 | 3330 |
| 512 noise | 9714 | 2513 | 980 | 814 | 3830 |
| 512 periodic | 10054 | 2934 | 977 | 882 | 3450 |
| 512 churn | 9889 | 9895 | 997 | 1173 | 3909 |
| 512 boundaries | 8735 | 2805 | 1207 | 1071 | 3539 |
| 512 interleaved | 9706 | 3054 | 986 | 835 | 3876 |

Index + relevante cache sneller volgens medianen in 15/18 reeksen versus index direct; bij churn 17-26% langzamer. Sommige gepaarde ranges kruisen 1; geen statistische significantieclaim. Full hash langzamer dan direct index in alle 18. Direct index op kind voorkomt al het grootste deel van de regelinspecties. Dit is een microbenchmark met discrete, synthetische regels; nog geen optimale directe comparator, geen complexe semantische besluitvorming of echte modelkosten.

Negatieve controle zonder level: 90+180+104=374 afwijkingen in drie bevroren reeksen. De bevroren boundary-reeks wijzigt policy tegelijk met anchor; een aanvullende, niet vooraf bevroren policy-only-paarproef detecteert één verkeerde route wanneer policy uit de sleutel verdwijnt. Dit is een afzonderlijke diagnostische tegenproef, niet onderdeel van de 90.

Broncode Git-blob 2055431ea7fd8f82b88e6e8eec737f7af0728f07; alle 810 ruwe timingblokken en 162 gepaarde armvolgordes in raw-timings.json.gz (blob d64d00ceeaaad9e020adcc37bf08cf5a4858c1e8). De volledige lokale evidence.json heeft SHA-256 1102c7f8301664badb4026ecd742d5360980ff630bf917c7f319a043df78adab. Reproduceer met python benchmark.py vanuit deze map. De gekozen parameters en proefnummer zijn experimenteel, geen productbesluit. Geen merge of onafhankelijke review.
