# apt full-upgrade

> Upgrade alle geïnstalleerde pakketten en verwijder daarbij indien nodig geïnstalleerde pakketten om het hele systeem te upgraden.
> Zie ook: `apt upgrade`.
> Meer informatie: <https://manned.org/apt.8>.

- Upgrade alle geïnstalleerde pakketten en verwijder indien nodig pakketten:

`sudo apt full-upgrade`

- Simuleer de upgrade zonder daadwerkelijke wijzigingen aan te brengen:

`apt full-upgrade {{[-s|--simulate]}}`

- Upgrade alle geïnstalleerde pakketten en beantwoord alle prompts automatisch met ja:

`sudo apt full-upgrade {{[-y|--yes]}}`

- Download de pakketten zonder ze uit te pakken of te installeren:

`sudo apt full-upgrade {{[-d|--download-only]}}`
