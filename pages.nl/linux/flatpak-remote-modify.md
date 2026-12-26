# flatpak remote-modify

> Wijzig de opties van een bestaande externe repository.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-remote-modify>.

- Wijzig de URL van een externe repository:

`flatpak remote-modify --url {{remote_url}} {{remotenaam}}`

- Schakel een externe repository uit:

`flatpak remote-modify --disable {{remotenaam}}`

- Schakel een externe repository in:

`flatpak remote-modify --enable {{remotenaam}}`

- Schakel een externe repository uit in de configuratie per gebruiker:

`flatpak remote-modify {{[-u|--user]}} --disable {{remotenaam}}`
