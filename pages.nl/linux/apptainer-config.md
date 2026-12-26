# apptainer config

> Beheer diverse Apptainer-configuraties.
> Meer informatie: <https://apptainer.org/docs/user/main/cli/apptainer_config.html>.

- Voeg een fakeroot-gebruikerstoewijzing toe:

`sudo apptainer config fakeroot {{[-a|--add]}} {{gebruikersnaam}}`

- Verwijder een fakeroot-gebruikerstoewijzing:

`sudo apptainer config fakeroot {{[-r|--remove]}} {{gebruikersnaam}}`

- Schakel een fakeroot-gebruikerstoewijzing in:

`sudo apptainer config fakeroot {{[-e|--enable]}} {{gebruikersnaam}}`

- Schakel een fakeroot-gebruikerstoewijzing uit:

`sudo apptainer config fakeroot {{[-d|--disable]}} {{gebruikersnaam}}`

- Toon de huidige waarde van een globale configuratiedirective:

`sudo apptainer config global {{[-g|--get]}} {{directive}}`

- Stel de waarde van een globale configuratiedirective in:

`sudo apptainer config global {{[-s|--set]}} {{directive}} {{waarde}}`

- Verwijder de waarde van een globale configuratiedirective:

`sudo apptainer config global {{[-u|--unset]}} {{directive}} {{waarde}}`

- Zet een globale configuratiedirective terug naar de standaardwaarde:

`sudo apptainer config global {{[-r|--reset]}} {{directive}}`
