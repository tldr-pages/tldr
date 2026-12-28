# systemd-escape

> Escape tekenreeksen voor gebruik in systemd-eenheidsnamen.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-escape.html>.

- Escape de opgegeven tekst:

`systemd-escape {{tekst}}`

- Maak het escapen ongedaan:

`systemd-escape {{[-u|--unescape]}} {{tekst}}`

- Behandel de opgegeven tekst als een pad:

`systemd-escape {{[-p|--path]}} {{tekst}}`

- Voeg het opgegeven achtervoegsel toe aan de geëscapete tekst:

`systemd-escape --suffix {{achtervoegsel}} {{tekst}}`

- Gebruik een sjabloon en voeg de geëscapete tekst erin in:

`systemd-escape --template {{sjabloon}} {{tekst}}`
