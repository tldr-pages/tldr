# flatpak remote-add

> Voeg een externe repository toe aan de Flatpak-configuratie.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-add>.

- Voeg een externe repository toe:

`flatpak remote-add {{remotenaam}} {{remote_url}}`

- Voeg een externe repository alleen toe als deze nog niet bestaat:

`flatpak remote-add --if-not-exists {{remotenaam}} {{remote_url}}`

- Voeg een externe repository alleen toe voor de huidige gebruiker:

`flatpak remote-add {{[-u|--user]}} {{remotenaam}} {{remote_url}}`

- Voeg een externe repository toe vanuit een `.flatpakrepo`-bestand of URL:

`flatpak remote-add {{remotenaam}} {{pad/naar/bestand.flatpakrepo|https://voorbeeld.nl/bestand.flatpakrepo}}`
