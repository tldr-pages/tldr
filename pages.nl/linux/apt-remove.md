# apt remove

> Verwijder pakketten voor op Debian gebaseerde distributies.
> Meer informatie: <https://manned.org/apt.8>.

- Verwijder een of meer pakketten:

`sudo apt remove {{pakket1 pakket2 ...}}`

- Verwijder een of meer pakketten en hun configuratiebestanden:

`sudo apt remove --purge {{pakket1 pakket2 ...}}`

- Verwijder pakketten en verwijder automatisch ongebruikte afhankelijkheden:

`sudo apt remove --autoremove {{pakket1 pakket2 ...}}`

- Beantwoord alle prompts tijdens het verwijderen van pakketten automatisch met ja:

`sudo apt remove {{[-y|--yes]}} {{pakket}}`

- Simuleer het verwijderen van pakketten zonder daadwerkelijke wijzigingen aan te brengen:

`apt remove {{[-s|--simulate]}} {{pakket}}`
