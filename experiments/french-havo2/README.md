# Frans havo 2: wanneer mag de assistent helpen?

Dezelfde zin vraagt niet altijd om dezelfde reactie. Tijdens begeleid oefenen kan de assistent vragen welke vorm van *aller* bij *je* hoort. Tijdens de zelfstandige vervolgtaak geeft de assistent geen inhoudelijke hulp. Een goede herziening met hulp telt niet als zelfstandige uitvoering.

## De proef draaien

Gebruik Python 3.10 of hoger. Exporteer eerst de kennisbank op [commit `b42501d`](https://github.com/E-AI-MODEL/education-knowledge-framework/tree/b42501d452f58da204b7ec3d4dc2798c50c4c4e6) van de kennisbank en geef de uitvoermap aan de tests mee:

```sh
python3 /pad/naar/education-knowledge-framework/knowledge/engineering/export_trial.py --output /tmp/ekf-frans
EKF_TRIAL_EXPORT=/tmp/ekf-frans python3 -m unittest discover -s experiments/french-havo2 -v
```

De proef controleert de kaartversie, de checksum en de aangehaalde record-ID's. De kaart bepaalt per fase welke reactie mag worden gekozen. De code kiest rechtstreeks uit de toegestane reacties. Een fase verandert alleen na een expliciet docentbesluit. Alleen een nieuwe, afgeronde inzending bij de zelfstandige taak telt mee, en alleen als de leerling die zonder inhoudelijke hulp heeft gemaakt. De docent beoordeelt het werk; de code stelt geen beheersing vast.

De lesomgeving geeft elke ingeleverde reactie een vaste ID. Een conceptbewerking telt niet als poging. Wordt dezelfde inzending opnieuw verwerkt, dan verandert de hulp niet. Levert de leerling dezelfde zin opnieuw in, dan kan de volgende vorm van hulp wel aan de beurt zijn.

De proeven leveren zelf de afgebakende waarnemingen aan. De code leidt geen denkfout af uit vrije leerlingtekst en gebruikt geen model. Twee mogelijke verklaringen voor hetzelfde antwoord blijven dus twee mogelijkheden. Een volgende proef kan apart onderzoeken of een beoordelaar of parser die gevallen betrouwbaar onderscheidt.

## Uitvoering zonder model

De [besliskaart](../../research/decision-map/README.md) scheidt vaste routes, zoals het ophalen van een bekende, toegestane hint, van interpretatie van vrije invoer. De [vergelijking met een directe tabel](../4a/strategy-cost/TABLE-RESULTS.md) liet bovendien zien dat strategiehergebruik niet vanzelf sneller is. Daarom kiest deze proef een regel rechtstreeks en gebruikt ze geen strategiecache en geen beurtenteller. De eerdere technische proeven blijven ongewijzigd.

Dit is een lokale proef met fictieve reacties, geen koppeling aan een live klas of meting van leerwinst, antwoordkwaliteit of tokens.
