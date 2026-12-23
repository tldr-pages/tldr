# systemctl preset-all

> Zet de inschakelstatus van alle geïnstalleerde eenheden terug naar de standaardwaarden uit de preset-beleidsbestanden.
> Zie ook: `systemctl preset`, `systemctl list-unit-files`.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#preset-all>.

- Zet de inschakelstatus van alle geïnstalleerde eenheden terug:

`sudo systemctl preset-all`

- Schakel alleen in als dit in het preset-beleid als ingeschakeld is gemarkeerd:

`sudo systemctl preset-all --preset-mode enable-only`

- Schakel alleen uit als dit in het preset-beleid als uitgeschakeld is gemarkeerd:

`sudo systemctl preset-all --preset-mode disable-only`

- Onderdruk de uitvoer en geef alleen de afsluitcode terug:

`sudo systemctl preset-all {{[-q|--quiet]}}`
