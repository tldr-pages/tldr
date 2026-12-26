# pip inspect

> Inspecteer de Python-omgeving en maak een rapport in JSON-formaat.
> Meer informatie: <https://pip.pypa.io/en/stable/cli/pip_inspect/>.

- Inspecteer de huidige omgeving:

`pip inspect`

- Inspecteer en sla de uitvoer op in een bestand:

`pip inspect >{{omgevingsrapport.json}}`

- Inspecteer alleen lokaal geïnstalleerde pakketten (niet globaal):

`pip inspect --local`

- Inspecteer alleen door de gebruiker geïnstalleerde pakketten:

`pip inspect --user`

- Inspecteer pakketten in een specifiek pad:

`pip inspect --path {{pad/naar/omgeving}}`

- Inspecteer met uitgebreide uitvoer (Opmerking: de vlag `-v` kan worden herhaald om de uitgebreidheid te verhogen):

`pip inspect {{[-v|--verbose]}}`
