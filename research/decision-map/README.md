# 4a.8 | Besliskaart uit bestaande projectkennis

29 november 2026. Technische brongebonden inventarisatie, geen nieuw onderwijsmodel, lespakket, productiearchitectuur of bewijs van tokenbesparing. Nummer 4a.8 en onderstaande indeling zijn voorstellen. Basis: ddf423832e9f8caa1b9740c4b63e74836fd3c963.

## Beslissing

Compileer **de bekende beslisregel en toegestane uitvoeringsvorm**, niet een vermeende interpretatie van nog onbekende leerlinginvoer. Autorisatie, actuele waarnemingen en revisiecontrole blijven op het moment van uitvoering. Een niet-gedekte aanvraag kan ook via verduidelijking, een gespecialiseerde toets of een mens worden opgelost. Nergens is aangetoond dat een LLM de enige mogelijke uitvoerder is.

De metingen in [4a.7](https://github.com/E-AI-MODEL/EAI-teacher-assistent/blob/ddf423832e9f8caa1b9740c4b63e74836fd3c963/experiments/4a/strategy-cost/TABLE-RESULTS.md) laten zien dat relevante hergebruikcontrole niet vanzelf sneller is dan een directe gecompileerde tabel. Dat is een reden om te beginnen met een goedkope directe representatie, geen bewijs dat alle echte strategieën compileerbaar zijn. P/S/R/M blijven afzonderlijke onderzoeksfactoren. Gewone lookup en verplichte controles worden niet toegerekend aan een modelbypass.

## Alle 15 bestaande functies, geen nieuwe vakinhoud

De 15 regels hieronder komen een-op-een uit de [functiematrix](https://github.com/E-AI-MODEL/EAI-teacher-assistent/blob/ddf423832e9f8caa1b9740c4b63e74836fd3c963/research/FUNCTIONELE-EISEN.md#L20-L48). De indeling benoemt een voorlopig technisch pad, niet bewezen dekking van echte aanvragen. Zie decision-map.json voor vereiste runtime-invoer, tegenvoorbeelden, bron-ID's en herkomst.

| Functie | Vooraf vast te leggen | Uitvoering zonder model waar passend | Grens |
| --- | --- | --- | --- |
| F01 Lescontext ophalen | ID's, bronmanifest, versie-index | Exacte lookup na actuele autorisatie | Vraag gericht om ID/context; geen fuzzy herstel van een gezaghebbende ID |
| F02 Leerdoel en hulpgrens | Door bevoegde auteur/docent vastgelegde doelen en toegestane hulp | Selecteer geldige regel, bewaak grens bij uitvoering en aflevering | Verduidelijking of menselijke beslissing; model mag beleidswijziging niet vaststellen |
| F03 Hulpvraag begrijpen | Expliciete acties, getypeerde invoerslots, bekende intentie-ID's | Exact bekende expliciete actie; geen trefwoord als bewijs van intentie | Gerichte vraag, gespecialiseerde parser of begrensd modelvoorstel; niet bewezen welke beste is |
| F04 Gesloten antwoord controleren | Geautoriseerde antwoordset, equivalenties, vooraf geteste toetsfunctie | Deterministische vergelijking binnen formeel domein | UNKNOWN bij niet ondersteunde notatie; gespecialiseerde toets of menselijke beoordeling |
| F05 Vrij antwoord controleren | Afgebakende toetsbare eigenschappen en expliciete criteria | Gespecialiseerde controle voor formeel toetsbare eigenschappen | Open uitleg/redenering vraagt mogelijk model- of menselijke interpretatie; geen automatisch volledig oordeel |
| F06 Hint kiezen | Geautoriseerde hint-ID's, voorwaarden en prioriteiten | Unieke toepasselijke regel kiest vooraf gecontroleerde hint; overlap is expliciet | Verduidelijking, keuzevoorstel of nieuwe begrensde hint; inhoudelijke review later |
| F07 Wedervraag stellen | Goedgekeurde vragen en invulslots | Vaste vraag bij exact bekend ontbrekend veld | Betekenisafhankelijke vraag kan door model worden voorgesteld; mens kan ook interpreteren |
| F08 Uitleg geven | Gecontroleerde bronpassages, uitleg- en voorbeeld-ID's, toegestane vorm | Exacte passage of vooraf gecontroleerde uitleg direct ophalen | Nieuwe contextgebonden uitleg kan modeltaak zijn; geen garantie op betekenisbehoud |
| F09 Ondersteuning afbouwen | Toegestane overgangen en guardcontract, niet de diagnose van een leerling | Voer alleen geldige expliciete overgang uit | Onvoldoende of botsende observaties: niet automatisch afbouwen; voorstel of docentbesluit |
| F10 Bronselectie | Exacte ID-index, toegestane metadata, tekstindex en revisiekoppeling | Exacte identiteit eerst; toegestane kandidaten vóór ranking | Bij inhoudelijke ambiguïteit gericht zoeken, verduidelijken of reranken; geen bewijs van juiste passage uit score |
| F11 Taalsteun | Goedgekeurde woordenlijst, vaste vertaling, toegestane hulpvorm | Exact toegestane lookup of vaste template | Vrije vertaling of uitleg alleen waar passend; geen automatische overname van de geoefende vaardigheid |
| F12 Docent informeren | Definities van tellers, aggregaties en toegestane rapportvelden | Beschrijvende telling en selectie van expliciete feiten | Samenvatting van vrije tekst mogelijk; inferenties niet als observatie vastleggen |
| F13 Onderbreken en herstellen | Statuscontract, geregistreerde foutpaden, budget- en overgangsregels | Idempotentie, afwijzing, stop, foutpad en begrensde retry | Geen model voor bevoegdheid of foutafhandeling; expliciete onbeschikbaarheid |
| F14 Onafhankelijke vervolgtaak | Vooraf goedgekeurde nieuwe taak en ingestelde hulpgrens | Vaste opdrachtselectie en technische blokkade van inhoudelijke hulproutes | Geen inhoudelijke modelsteun tijdens meting; gelijkwaardigheid/leerclaim later beoordelen |
| F15 Verbruik registreren | Meetcontract, definities en route-ID's | Registratie en berekening; onbekende usage blijft onbekend | Geen model nodig; geen verzonnen tokens of inferentie uit tekens |

## Tien gedeelde technische beslissingen

- **T01 Valideer en compileer versiegebonden manifest** (DPR09/11/16/35; R10-01/03/04; R11-01/02): Geen vrije code; bron/beleid/compilerrevisie en digest; afgeleide gegevens scheiden van bron.
- **T02 Actuele rechten, scope, toegestane operatie en revisie** (DPR26/36/38; R10-10/11): Geen toestemming uit artifact, model of cache; hercontrole vóór aflevering.
- **T03 Selecteer exacte passende regel of kandidaat-ID's** (DPR18/26/33/36; R10-17): Unique match alleen bij bewezen toepasselijkheid; expliciete prioriteit/conflict/UNKNOWN.
- **T04 Projecteer benodigde context en bewijsreferenties** (DPR10/22/23/24; R10-09; R11-05): Bronversie en toegestane noodzakelijke velden; geen afkappen van betekenis.
- **T05 Bouw modeltaak uit geselecteerde getypeerde gegevens** (DPR16/27; R10-09/18): Eén afgebakende taak waar nodig; geen verplichte classifier, reviewer of embedding.
- **T06 Controleer werkelijk voorstel en afleverbare inhoud** (DPR34/38; R11-14): Exacte regeluitkomst bij RULE; modelvorm/referenties controleren zonder semantische garantie.
- **T07 Bewaar alleen onderbouwde strategie-afhankelijkheden** (DPR01–08; R11-13): Eerst goedkope directe beslissing; meet netto voordeel, ongeldige waarneming reset en actuele autorisatie.
- **T08 Observeer feiten en afgeleide hypothesen afzonderlijk** (DPR13/19/20; R10-12): Geobserveerde gebeurtenis is niet hetzelfde als modelvermoeden; geen automatische promotie tot bronwaarheid.
- **T09 Modelreadiness, retries, budget, herstel en routebereik** (DPR15/28/30/31/32/38; R10-06/08): D nooit externe inferentie; stub geen bewijs van productie-egress; alle attempts tellen.
- **T10 Representatie en serialisatie** (DPR17/21/23; R11-12): JSON, LIM of TOON alleen na roundtrip en werkelijk tokenizerverbruik; verlies van betekenis blokkeert vergelijking.

## Herkomst uit eerder werk

De historische records zijn herlezen in de [openbare afgeleide ronde 09](https://github.com/E-AI-MODEL/EAI-teacher-assistent/blob/ddf423832e9f8caa1b9740c4b63e74836fd3c963/research/register/RONDE-09-AFGELEID.md), [ronde 10](https://github.com/E-AI-MODEL/EAI-teacher-assistent/blob/ddf423832e9f8caa1b9740c4b63e74836fd3c963/research/register/RONDE-10-VERDIEPING.md) en [ronde 11](https://github.com/E-AI-MODEL/EAI-teacher-assistent/blob/ddf423832e9f8caa1b9740c4b63e74836fd3c963/research/register/RONDE-11-VERGELIJKING.md). Dat zijn deels afgeleiden, deels eerdere code-inspecties; niet allemaal onafhankelijke mechanismen. Geen besloten broncode of nieuwe private gegevens opgenomen. De oorspronkelijke ToolCompiler-code is nog steeds niet teruggevonden; een historisch manifestontwerp bewijst geen werkende compiler.

Vijf oorspronkelijke openbare bronbestanden zijn opnieuw op de vastgelegde revisies ingezien:
- [Gamma Portal: SSOT-selectors](https://github.com/E-AI-MODEL/eai-gamma-portal/blob/444d1373f83dcd2d5ace6f0ad931c448874b7807/src/lib/ssot-selectors.ts#L35-L145) selecteren vereiste tracevelden, guardrails, constraints en adapterbeleid uit bestaande gegevens. Dit toont selectie, geen afdwinging van alle regels. Geen oude Gamma- of EAI-rubricsemantiek overnemen.
- [EAIhome: search.py](https://github.com/E-AI-MODEL/EAIhome/blob/52356fc75097da7f6361739f29d49182cc9d0b2a/src/eaihome/search.py#L124-L154) filtert groepen in SQL vóór ranking. De caller-groep is geen authenticatie. Het indexeert meerdere versies; actuele autorisatie en keuze van de geldige lesversie blijven aparte functies.
- [EAIwork: gateway.ts](https://github.com/E-AI-MODEL/EAIwork-/blob/8754936ffe594766339e8f8493c963c41a0b4206/packages/gateway/src/gateway.ts#L89-L150) bouwt een beperkte capsule en stuurt die naar de provider. Het model ontvangt een lokale taak; beperking van context is niet hetzelfde als semantische juistheid of volledige isolatie.
- [EAT_me: cycle.py](https://github.com/E-AI-MODEL/EAT_me/blob/deda94ffb80c4c9b78f40afe23d2db09e65673ea/eatme/cycle.py#L24-L48) bevat een vaste fasevolgorde en selecteert naburige rubric-ID's. Onbekende fase geeft een lege set; de burenselectie loopt rond. Gebruik als technisch voorbeeld voor indexering, niet als actuele EAI-toestandsmachine.
- [EAIwork: authz.ts](https://github.com/E-AI-MODEL/EAIwork-/blob/69f5793f633ae6be6e22ef6c8eeeab5158fe147e/packages/server/src/authz.ts#L18-L32) scheidt lezen, schrijven, checks en workerrechten. Een functie die scope controleert bewijst niet dat alle callers haar gebruiken. De controle moet op het daadwerkelijke uitvoer- en afleverpad staan.

Deze inspectie is geen nieuwe volledige audit van alle eerdere repositories, geen nieuwe testuitvoering en geen hergebruiklicentie. De openbare afgeleiden blijven gescheiden van de interne bronkoppelingen. Oude classificaties worden niet naar nieuwe EAI-semantiek vertaald. Voor nieuwe onderwijsinhoud geldt het daarvoor bestemde werkpakket in het [plan](https://github.com/E-AI-MODEL/EAI-teacher-assistent/blob/ddf423832e9f8caa1b9740c4b63e74836fd3c963/docs/PLAN.md#L26-L43); ook de bestaande [Frans-schets](https://github.com/E-AI-MODEL/EAI-teacher-assistent/blob/ddf423832e9f8caa1b9740c4b63e74836fd3c963/curriculum/french-havo2/USE-CASE.md) blijft ongewijzigd.

## Voorgestelde volgende kleine proef

Geen nieuwe generieke synthetische strategiebenchmark. Onderzoek één versiegebonden **instructiekaart** als technisch artifact uit T01/T03/T04: bestaande taak-ID's, geautoriseerde referenties, bekende acties, expliciete guards, vormcontract en ontbrekende velden. Gebruik uitsluitend neutrale records en dezelfde oude autorisatie- en afleverinvarianten. Vergelijk een directe gevalideerde representatie, een per-aanvraag samengestelde kaart en een vooraf samengestelde versiegebonden kaart. Laat een eerder opgevraagde kaart niet stilzwijgend bevoegdheid verlenen. Meet echte compilaties, hergebruik over meerdere sessies, revisie/invalidatie, foutgevallen, contextbytes en werkelijke verwerkingstijd inclusief opbouw. Verifieer dat bekende acties zonder model de juiste uitvoeringsroute bereiken, en dat UNKNOWN/ambigu niet stiekem een regelmatch wordt. Bevries concrete input en verwachtingen vóór kandidaatcode.

Dit is de kleinste vervolgstap om de eerdere SSOT/instructiekaart/manifestbevindingen concreet aan het projectcontract te verbinden. Daarna, na een afzonderlijk fasebesluit, kan een inhoudelijk gevalideerde taakset bepalen welk deel van vrije invoer betrouwbare interpretatie nodig heeft. Een LLM is daarbij één kandidaat, geen vooraf vastgestelde noodzakelijkheid. Werkelijke token-, kwaliteit- en kostenclaims vereisen echte modelmetingen en passend vergelijkingsmateriaal. Geen toestemming voor betaalde inferentie of merge afgeleid uit dit document.

## Status

15 bestaande functies in kaart, 10 gedeelde technische beslissingen, vijf oorspronkelijke publieke codebestanden opnieuw ingezien; geen kandidaatcode of nieuwe benchmark uitgevoerd. Afzonderlijke Codex-review van PR #4 blijft open wegens de laatst gemelde gebruikslimiet. PR #4 en de resultaten van 4a.6 en 4a.7 blijven ongewijzigd.
