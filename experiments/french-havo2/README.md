# Frans havo 2: wanneer mag de assistent helpen?

Dezelfde zin vraagt niet altijd om dezelfde reactie. Tijdens begeleid oefenen kan de assistent vragen welke vorm van *aller* bij *je* hoort. Tijdens de zelfstandige vervolgtaak geeft de assistent geen inhoudelijke hulp. Een goede herziening met hulp telt niet als zelfstandige uitvoering.

## De proef draaien

Gebruik Python 3.10 of hoger. Open een terminal in de hoofdmap van Teacher Assistent en haal de kennisbank op vanaf [commit `b42501d`](https://github.com/E-AI-MODEL/education-knowledge-framework/tree/b42501d452f58da204b7ec3d4dc2798c50c4c4e6); de proef gebruikt geen API-sleutel:

```sh
werkmap=$(mktemp -d)
git clone https://github.com/E-AI-MODEL/education-knowledge-framework.git "$werkmap/framework"
git -C "$werkmap/framework" checkout --detach b42501d452f58da204b7ec3d4dc2798c50c4c4e6
python3 "$werkmap/framework/knowledge/engineering/export_trial.py" --output "$werkmap/export"
EKF_TRIAL_EXPORT="$werkmap/export" python3 -m unittest discover -s experiments/french-havo2 -v
```

De proef controleert de kaartversie, de checksum en de aangehaalde record-ID's. De kaart bepaalt per fase welke reactie mag worden gekozen. De code kiest rechtstreeks uit de toegestane reacties. Een fase verandert alleen na een expliciet docentbesluit. Alleen een nieuwe, afgeronde inzending bij de zelfstandige taak telt mee, en alleen als de leerling die zonder inhoudelijke hulp heeft gemaakt. De docent beoordeelt het werk; de code stelt geen beheersing vast.

De lesomgeving legt bij ontvangst de taak-ID, poging-ID, inzendings-ID en afronding vast. De proef weigert een inzending die niet bij de huidige taak én poging hoort. Een conceptbewerking telt niet als poging. Wordt dezelfde inzending opnieuw verwerkt, dan verandert de hulp niet; wijkt de nieuwe melding af, dan weigert de proef die. Levert de leerling dezelfde zin opnieuw in, dan kan met een nieuwe inzendings-ID de volgende vorm van hulp aan de beurt zijn.

Bij een docentbevestigde faseovergang bewaart de proef de afgesloten poging (fase, taak, poging-ID, inhoudelijke hulp, inzendingen en gekozen reacties) in een afzonderlijk, onveranderlijk journaal in de teruggegeven toestand. De nieuwe poging begint zonder oude inzendingen of hulpstatus. Het journaal is geen bewijs dat een leerling zelfstandig werkte en wordt niet op schijf bewaard; een toekomstige leskoppeling moet de opslag en bewaartermijn regelen.

Ook de bewijscontrole vereist dat de aanvrager de oorspronkelijke taak-ID, poging-ID en inzendings-ID samen doorgeeft. Een vertraagd verzoek voor een afgesloten poging levert geen zelfstandig bewijs op, zelfs als de nieuwe poging dezelfde inzendings-ID gebruikt. De identiteit mag niet achteraf uit de huidige fase worden ingevuld.

Een ingeleverd deelantwoord kan feedback krijgen in de begeleide fase, maar telt niet als zelfstandig werk. De bewijscontrole leest de eerder vastgelegde afronding en laat die niet achteraf doorgeven. In deze proef komt die status uit fictieve waarnemingen. Bij een latere leskoppeling moet de lesomgeving zelf de identiteit en volledigheid van de inzending vaststellen.

De tests voeren waarnemingen in, zoals een herkenbare vervoegingsfout of een antwoord met meer dan één mogelijke verklaring. De code leidt geen denkfout af uit vrije leerlingtekst en gebruikt geen model. Twee mogelijke verklaringen voor hetzelfde antwoord blijven dus twee mogelijkheden.

Dit is een lokale proef met fictieve reacties, geen koppeling aan een live klas of meting van leerwinst, antwoordkwaliteit of tokens.
