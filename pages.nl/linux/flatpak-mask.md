# flatpak mask

> Maskeer updates en automatische installatie.
> Meer informatie: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-mask>.

- Negeer updates voor een specifieke flatpak:

`flatpak mask {{com.example.app}}`

- Maak het negeren van updates ongedaan:

`flatpak mask --remove {{com.example.app}}`

- Toon alle momenteel gemaskeerde patronen:

`flatpak mask {{--system|--user}}`
