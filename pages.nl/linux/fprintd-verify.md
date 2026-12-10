# fprintd-verify

> Verifieer vingerafdrukken tegen de database.
> Meer informatie: <https://manned.org/fprintd-verify>.

- Verifieer alle opgeslagen vingerafdrukken van de huidige gebruiker:

`fprintd-verify`

- Verifieer een specifieke vingerafdruk van de huidige gebruiker:

`fprintd-verify {{[-f|--finger]}} {{left-thumb|left-index-finger|left-middle-finger|left-ring-finger|left-little-finger|right-thumb|...}}`

- Verifieer vingerafdrukken van een specifieke gebruiker:

`fprintd-verify {{gebruikersnaam}}`

- Verifieer een specifieke vingerafdruk van een specifieke gebruiker:

`fprintd-verify {{[-f|--finger]}} {{vinger_naam}} {{gebruikersnaam}}`

- Laat het proces mislukken als een vingerafdruk niet overeenkomt met de opgeslagen vingerafdrukken van de huidige gebruiker:

`fprintd-verify --g-fatal-warnings`

- Toon help:

`fprintd-verify {{[-h|--help]}}`
