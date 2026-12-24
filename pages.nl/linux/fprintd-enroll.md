# fprintd-enroll

> Registreer vingerafdrukken in de database.
> Meer informatie: <https://manned.org/fprintd-enroll>.

- Registreer de rechterwijsvinger voor de huidige gebruiker:

`fprintd-enroll`

- Registreer een specifieke vinger voor de huidige gebruiker:

`fprintd-enroll {{[-f|--finger]}} {{left-thumb|left-index-finger|left-middle-finger|left-ring-finger|left-little-finger|right-thumb|...}}`

- Registreer de rechterwijsvinger voor een specifieke gebruiker:

`fprintd-enroll {{gebruikersnaam}}`

- Registreer een specifieke vinger voor een specifieke gebruiker:

`fprintd-enroll {{[-f|--finger]}} {{vinger_naam}} {{gebruikersnaam}}`

- Toon help:

`fprintd-enroll --help`
