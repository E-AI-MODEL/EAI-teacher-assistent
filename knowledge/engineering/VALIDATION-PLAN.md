# Technische uitwerking van de kwaliteitscontrole

Dit document beschrijft te bouwen controles. Er is nog geen validator, generator of importproef uitgevoerd in deze wijziging.

De inhoudelijke eisen staan in [plan van aanpak](../PLAN-VAN-AANPAK.md), [kwaliteitsprofielen](../register/quality-profiles.json) en [vulprotocol](../register/fill-protocol.json). Techniek mag geen nieuwe inhoudelijke eisen toevoegen of bestaande afzwakken.

## Eerst bouwen
- Parser en versiecontrole van masterregister, profielen en batchmanifest. Controleer dat elk actief recordtype naar een toepasselijk profiel verwijst.
- Schema- en veldcontrole: onderscheid verplichte inhoud, voorwaardelijke toepassing, onbekend, ontbrekend en gemotiveerd niet van toepassing. Weiger lege waarden en bekende invulplaceholders. Een schema kan geen inhoudelijke kwaliteit bewijzen.
- Verwijzingscontrole: unieke IDs, bestaande endpoints, verklaarde indexwaarden en relatiebetekenissen, toepasselijkheid, versie en bronidentiteit. Bewaar context van een relatie.
- Broncontrole: manifest, hashes, tellingen en afleidingsverwijzingen. Bewaar oorspronkelijke versies en verschillen.
- Batchrapport: aantallen per profiel, toepasselijke veldnoemers, kwaliteitsstatussen, fouten, herstel, steekproefselectie en dekkingsdelta. Geen samengevoegde kwaliteitsscore.
- Overdrachtstest: importeer zelfstandige kennis in een schone omgeving zonder oorspronkelijke applicatie, besloten bronapplicatie, commandengine of modelprovider.

## Negatieve regressies
De validator moet afkeuren of expliciet als openstaand markeren: ontbrekend verplicht veld, generieke placeholder, onbekende verplichte bronversie, niet-toepasselijk zonder reden, gebroken relatie, dubbele identiteit, verkeerde profielversie, onverklaarde bronreductie, verwisselde doelcontext, onterechte samengevoegde betekenis, synthetische waarneming als bewezen resultaat, en een verplicht intern command of hulpmiddel om inhoud te gebruiken.

Een inhoudelijk onjuist maar syntactisch geldig antwoord moet in een inhoudelijke test of deskundige beoordeling aan het licht komen, niet ten onrechte als door schema gevalideerd worden gerapporteerd. Maak positieve en negatieve referenties per actief profiel, inclusief inhoudsvariatie en betekenisvolle korte records.

## Versies en uitvoering
Controleer ieder werkpakket met dezelfde bevroren profielversies. Bij wijziging een migratiecontrole en regressie op de referentieset en afzonderlijke ongeziene set. Geautomatiseerde controles, modelbeoordeling en onafhankelijke vakinhoudelijke beoordeling blijven afzonderlijk traceerbaar.

De implementatie komt hier later; geen wijziging aan bestaande technische onderzoeken of runtime van Teacher Assistant.
