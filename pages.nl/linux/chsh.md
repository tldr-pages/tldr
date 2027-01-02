# chsh

> Verander de loginshell van een gebruiker.
> Onderdeel van `util-linux`.
> Meer informatie: <https://manned.org/chsh>.

- Stel een specifieke loginshell interactief in voor de huidige gebruiker:

`chsh`

- Toon beschikbare shells:

`chsh {{[-l|--list-shells]}}`

- Stel een specifieke loginshell in voor de huidige gebruiker:

`chsh {{[-s|--shell]}} {{pad/naar/shell}}`

- Stel een loginshell in voor een specifieke gebruiker:

`sudo chsh {{[-s|--shell]}} {{pad/naar/shell}} {{gebruikersnaam}}`
