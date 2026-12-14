# poetry-env

> Beheer virtuele omgevingen die bij een Poetry-project horen.
> Zie ook: `asdf`.
> Meer informatie: <https://python-poetry.org/docs/cli/#env>.

- Toon het commando om een virtuele omgeving te activeren:

`poetry env activate`

- Toon informatie over de huidige omgeving:

`poetry env info`

- Toon het pad van de huidige omgeving:

`poetry env info {{[-p|--path]}}`

- Toon het pad van het Python-uitvoerbare bestand van de huidige omgeving:

`poetry env info {{[-e|--executable]}}`

- Toon alle virtuele omgevingen die bij het huidige project horen (optioneel met het volledige pad):

`poetry env list --full-path`

- Verwijder specifieke of alle virtuele omgevingen die bij het huidige project horen:

`poetry env remove python {{pad/naar/uitvoerbaar_bestand|omgevingsnaam}} | poetry env remove --all`

- Activeer of maak een virtuele omgeving voor het project met het opgegeven Python-uitvoerbare bestand:

`poetry env use python {{pad/naar/uitvoerbaar_bestand}}`
