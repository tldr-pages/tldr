# apt reinstall

> Installeer pakketten opnieuw voor op Debian gebaseerde distributies.
> Meer informatie: <https://manned.org/apt.8>.

- Installeer een of meer pakketten opnieuw:

`sudo apt reinstall {{pakket1 pakket2 ...}}`

- Simuleer het opnieuw installeren van pakketten zonder daadwerkelijke wijzigingen aan te brengen:

`apt reinstall {{[-s|--simulate]}} {{pakket}}`

- Beantwoord alle prompts tijdens het opnieuw installeren automatisch met ja:

`sudo apt reinstall {{[-y|--yes]}} {{pakket}}`

- Download pakketbestanden zonder ze te installeren:

`sudo apt reinstall {{[-d|--download-only]}} {{pakket}}`
