# 4a.6 | Uitgevoerde integratieproef

29 november 2026, Python 3.13.5, lokaal in een afgeschermde omgeving zonder netwerktoegang. **Experimentele kandidaat, niet gemerged. Geen onafhankelijke goedkeuring.** Referentie PR #4: `f38bd0edd9327344a7adc122b2b31767034061eb`. Bevroren proef: `468f53c917b49319e1f5fcc3088974e47a8f867d`. Runner: `8ad145da41bc5bb5f784853bc317f9413c263d92`.

De kandidaat erft de volledige request-route van de byte-identieke referentieruntime. Alleen de opt-in waarnemings- en strategiebeoordeling zijn toegevoegd. Oude defaults, autorisatie, compiler, ledger, regelvalidatie, modeladapter en afleverroute blijven behouden.

| Meting | Per beurt | Relevante verandering |
|---|---:|---:|
| Geslaagde testreeksen | 22 | 22 |
| Uitgevoerde aanvragen | 92 | 92 |
| Strategieherbeoordelingen | 81 | 50 |
| Strategiehergebruik | 0 | 31 |
| Compilaties | 32 | 32 |
| Autorisatiecontroles | 155 | 155 |
| Enginecalls | 61 | 61 |
| Stubcalls | 8 | 8 |
| Contextbytes | 994 | 994 |

44/44 harde arm-reekscombinaties, 184/184 aanvragen, nul overgeslagen. 38,3% minder **aanroepen van de neutrale beoordelingsfunctie**. De aanvullende instrumentatie herhaalde alle 44 arm-reekscombinaties, vergeleek de daadwerkelijk aangeroepen functie met de trace per aanvraag en bevestigde 81 tegenover 50; geen functieaanroep op hergebruik. De functie is een triviale mapping, en de cache heeft eigen kosten. Geen aangetoonde besparing in tijd, tokens, modelcalls of geld.

De twee identieke observatiereeksen leveren per comparator dezelfde uitkomsten op: OK, CLARIFY, OK. Afwijking van de ruis-oracle: 1; afwijking van de andere oracle: 0. De strategie kan niet uit de neutrale observaties afleiden welke oracle de juiste is.

## Referentie en compatibiliteit

Alle oude invoer-, verwachte uitkomst-, runtime-, runner- en regressiebestanden zijn byte-identiek hersteld (Git-blobhashes gecontroleerd). Referentie: 60/60 scenario's, 122 traces, 70 stubpogingen, 9/9 unittest-methoden. De kandidaat met legacy-defaults: dezelfde aantallen, 9/9; volledige reports na verwijdering van started_at en duration_ns identiek. De eerste lokale integratie-uitvoering ging vooraf aan de herhaalde referentiesuite, omdat de oude bestanden nog moesten worden opgehaald; daarna volgden de exacte referentie-uitvoering en de definitieve kandidaatuitvoeringen. De bevroren verwachtingen zijn niet gewijzigd.

De eerste kandidaat gaf al dezelfde uitkomsten, maar berekende de triviale beslissing ook voor een cachehit. De definitieve kandidaat slaat de beslisfunctie bij een geldige cachehit daadwerkelijk over en bewaart zowel het signaal als de beslissing. De oorspronkelijke prototypebron en volledige metingen zijn behouden in het lokale bewijspakket.

## Herkomst en reproductie

Git-blobhashes: referentieruntime `1dec025dceb02c8af9e6c327935cb7f76726e199`; kandidaat `1e04bbe3fb3dbf691d12ca60d8ffbf83ffc3d323`; runner `97daf85329b3e79e3493577b29baf9ce0e3eaea6`; functieaanroepcontrole `bb44e4463cb49f1b450f2c9b952fddc0d306afd7`; legacy-wrapper `b5b6799d8c5999a4dbe82edb427bd4b510fce71f`.

Vanuit experiments/4a:
```sh
python run.py --report reference-evidence.json
python -m unittest -v test_regressions test_rule_contract
python integration/run_integration.py --preflight
python integration/run_integration.py --report integration-evidence.json
python integration/verify_legacy.py --report legacy-evidence.json
cd integration
python -m unittest -v test_review_calls
```

Definitieve integratierun gestart 2026-11-29T12:52:48.286285+00:00. SHA-256 volledige raw JSON: `89e1f8e31e652e2ac5d03969367cfc3c03880c14bf9309f4eaa109cae8e1eaa5`. Referentie-JSON: `649d6268e514e19da1603ee51c5ec1e9b8922c7bbd30d8bad68e9c4cf5f17533`. Legacy-JSON: `59fdd463438737f0143004d5c8788c9c409caee2109c594e88bad9032b14ce10`. Volledige lokale tar.xz met alle logs en beide kandidaatversies: Git-blob `7ca28d1dee42000dde4dc662f1f45e5029bff7e3`, SHA-256 `c6dcf9ddaec5ad968f8a9b19e1c0289cbba947eacba8b57b31fd6ad138ecf1b2`.

Geen echte inference, betaalde CI, productieauthenticatie, echte parallelle uitvoering, architectuurkeuze of leerclaim. Codex heeft geen inhoudelijk oordeel over PR #4 kunnen afleveren wegens de gebruikslimiet; de proef is uitgevoerd op een afzonderlijke branch op verzoek om door te gaan. Geen merge van PR #4 of deze kandidaat. Besluit pas na afzonderlijke beoordeling.
