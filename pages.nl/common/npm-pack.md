# npm pack

> Maak een tarball van een pakket.
> Meer informatie: <https://docs.npmjs.com/cli/pack/>.

- Maak een tarball van het huidige pakket in de huidige map:

`npm pack`

- Maak een tarball van een specifieke pakketmap:

`npm pack {{pad/naar/pakketmap}}`

- Simuleer het maken van de tarball zonder deze aan te maken:

`npm pack --dry-run`

- Maak een tarball zonder levenscyclusscripts uit te voeren:

`npm pack --ignore-scripts`

- Geef een aangepaste registry op waaruit pakketmetadata wordt opgehaald:

`npm pack --registry {{https://registry.npmjs.org/}}`
