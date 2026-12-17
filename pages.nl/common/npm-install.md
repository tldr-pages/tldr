# npm install

> Installeer Node-pakketten.
> Meer informatie: <https://docs.npmjs.com/cli/npm-install/>.

- Installeer afhankelijkheden uit `package.json`:

`npm {{[i|install]}}`

- Download een specifieke versie van een pakket en voeg deze toe aan de lijst met afhankelijkheden in `package.json`:

`npm {{[i|install]}} {{pakketnaam}}@{{versie}}`

- Download de nieuwste versie van een pakket en voeg deze toe aan de lijst met ontwikkelafhankelijkheden in `package.json`:

`npm {{[i|install]}} {{pakketnaam}} {{[-D|--save-dev]}}`

- Download de nieuwste versie van een pakket en installeer deze globaal (stel de installatielocatie in met `npm config set prefix`):

`npm {{[i|install]}} {{pakketnaam}} {{[-g|--global]}}`
