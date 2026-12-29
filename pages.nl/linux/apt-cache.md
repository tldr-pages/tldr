# apt-cache

> Querytool voor pakketten op Debian en Ubuntu.
> Meer informatie: <https://manned.org/apt-cache>.

- Zoek naar een pakket in je huidige bronnen:

`apt-cache search {{query}}`

- Toon informatie over een pakket:

`apt-cache show {{pakket}}`

- Toon of een pakket geïnstalleerd en up-to-date is:

`apt-cache policy {{pakket}}`

- Toon de afhankelijkheden van een pakket:

`apt-cache depends {{pakket}}`

- Toon pakketten die van een bepaald pakket afhankelijk zijn:

`apt-cache rdepends {{pakket}}`
