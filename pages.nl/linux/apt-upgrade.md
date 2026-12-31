# apt upgrade

> Installeer beschikbare upgrades van alle geïnstalleerde pakketten zonder pakketten te verwijderen.
> Zie ook: `apt full-upgrade`.
> Meer informatie: <https://manned.org/apt.8>.

- Upgrade alle geïnstalleerde pakketten:

`sudo apt upgrade`

- Simuleer de upgrade zonder daadwerkelijke wijzigingen aan te brengen:

`apt upgrade {{[-s|--simulate]}}`

- Upgrade alle geïnstalleerde pakketten en beantwoord alle prompts automatisch met ja:

`sudo apt upgrade {{[-y|--yes]}}`

- Download de pakketten zonder ze uit te pakken of te installeren:

`sudo apt upgrade {{[-d|--download-only]}}`
