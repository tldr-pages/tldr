# flatpak remote-delete

> Verwijder een externe repository uit de Flatpak-configuratie.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-delete>.

- Verwijder een externe repository:

`flatpak remote-delete {{remotenaam}}`

- Verwijder een externe repository uit de configuratie per gebruiker:

`flatpak remote-delete {{[-u|--user]}} {{remotenaam}}`

- Verwijder een externe repository uit de standaard systeembrede configuratie:

`flatpak remote-delete --system {{remotenaam}}`

- Forceer het verwijderen van een externe repository die momenteel in gebruik is:

`flatpak remote-delete --force {{remotenaam}}`
