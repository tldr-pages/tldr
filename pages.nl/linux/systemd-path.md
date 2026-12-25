# systemd-path

> Toon en bevraag systeem- en gebruikerspaden.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-path.html>.

- Toon een lijst met bekende paden en hun huidige waarden:

`systemd-path`

- Bevraag het opgegeven pad en toon de waarde ervan:

`systemd-path "{{padnaam}}"`

- Voeg `achtervoegsel_tekenreeks` toe aan de getoonde paden:

`systemd-path --suffix {{achtervoegsel_tekenreeks}}`

- Toon de versie:

`systemd-path --version`
