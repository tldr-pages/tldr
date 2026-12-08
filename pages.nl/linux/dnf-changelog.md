# dnf changelog

> Bekijk de changelogs van een bepaald pakket.
> Niet standaard onderdeel van `dnf`, maar ondersteund via `dnf-plugins-core`.
> Meer informatie: <https://dnf-plugins-core.readthedocs.io/en/latest/changelog.html>.

- Bekijk alle changelogs van een bepaald pakket:

`dnf changelog {{pakket}}`

- Bekijk alle changelogs van een bepaald pakket na een opgegeven datum:

`dnf changelog --since {{datum}} {{pakket}}`

- Bekijk de laatste `n` changelogs van een bepaald pakket:

`dnf changelog --count {{aantal}} {{pakket}}`

- Toon alleen nieuwe items voor pakketten die geüpgraded kunnen worden:

`dnf changelog --upgrades {{pakket}}`

- Toon help:

`dnf changelog --help-cmd`
