# apt purge

> Verwijder pakketten en hun configuratiebestanden.
> Opmerking: Verwijdert geen gebruikersconfiguraties die in de thuismap zijn opgeslagen.
> Meer informatie: <https://manned.org/apt.8>.

- Verwijder een pakket en de bijbehorende configuratiebestanden:

`sudo apt purge {{pakket}}`

- Verwijder een of meer pakketten en hun configuratiebestanden:

`sudo apt purge {{pakket1 pakket2 ...}}`

- Verwijder een pakket samen met de configuratiebestanden en ongebruikte afhankelijkheden:

`sudo apt purge --autoremove {{pakket}}`

- Simuleer het purgen van pakketten zonder daadwerkelijke wijzigingen aan te brengen:

`apt purge {{[-s|--simulate]}} {{pakket}}`

- Beantwoord alle prompts tijdens het verwijderen van pakketten automatisch met ja:

`sudo apt purge {{[-y|--yes]}} {{pakket}}`
