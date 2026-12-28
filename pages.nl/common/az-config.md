# az config

> Beheer de configuratie van de Azure CLI.
> Onderdeel van `azure-cli` (ook bekend als `az`).
> Meer informatie: <https://learn.microsoft.com/cli/azure/config>.

- Toon alle configuraties:

`az config get`

- Toon de configuraties van een specifieke sectie:

`az config get {{sectie_naam}}`

- Stel een configuratie in:

`az config set {{configuratie_naam}}={{waarde}}`

- Verwijder een configuratie:

`az config unset {{configuratie_naam}}`
