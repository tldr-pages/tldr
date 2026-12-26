# npm shrinkwrap

> Leg de afhankelijkheden van een pakket vast en maak een `npm-shrinkwrap.json`-bestand aan.
> Vergelijkbaar met `package-lock.json`, maar bedoeld voor gepubliceerde pakketten.
> Meer informatie: <https://docs.npmjs.com/cli/v11/npm-shrinkwrap>.

- Genereer een `npm-shrinkwrap.json`-bestand op basis van de huidige `package-lock.json`:

`npm shrinkwrap`

- Voer uit in productiemodus (sluit devDependencies uit):

`npm shrinkwrap --production`

- Forceer het opnieuw aanmaken van het shrinkwrap-bestand, ook als het al bestaat:

`npm shrinkwrap --force`
