# flatpak config

> Beheer de configuratie van Flatpak.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-config>.

- Toon alle configuratie-instellingen:

`flatpak config --list`

- Toon de waarde van een specifieke configuratie-instelling:

`flatpak config --get {{sleutel}}`

- Stel een configuratie-instelling in:

`flatpak config --set {{sleutel}} {{waarde}}`

- Verwijder een configuratie-instelling:

`flatpak config --unset {{sleutel}}`

- Toon systeembrede configuratie-instellingen in plaats van per gebruiker:

`flatpak config --system --list`
