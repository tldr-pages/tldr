# apt autoremove

> Verwijder pakketten die automatisch zijn geïnstalleerd om afhankelijkheden te vervullen en niet meer nodig zijn.
> Meer informatie: <https://manned.org/apt.8>.

- Verwijder alle pakketten die automatisch zijn geïnstalleerd en niet meer nodig zijn:

`sudo apt autoremove`

- Verwijder ongebruikte pakketten en hun configuratiebestanden (behoudt gebruikersconfiguraties in `/home`):

`sudo apt autoremove --purge`

- Verwijder een specifiek pakket en de bijbehorende ongebruikte afhankelijkheden:

`sudo apt autoremove {{pakket}}`

- Simuleer het verwijderen van pakketten zonder daadwerkelijke wijzigingen aan te brengen:

`apt autoremove {{[-s|--simulate]}}`

- Beantwoord alle prompts tijdens het verwijderen van pakketten automatisch met ja:

`sudo apt autoremove {{[-y|--yes]}}`
