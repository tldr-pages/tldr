# git ignore

> Toon/werk `.gitignore`-bestanden bij.
> Onderdeel van `git-extras`.
> Zie ook: `git ignore-io`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-ignore>.

- Toon de inhoud van alle globale en lokale `.gitignore`-bestanden:

`git ignore`

- Negeer bestand(en) privé door het bestand `.git/info/exclude` bij te werken:

`git ignore {{bestandspatroon}} {{[-p|--private]}}`

- Negeer bestand(en) lokaal door het lokale `.gitignore`-bestand bij te werken:

`git ignore {{bestandspatroon}}`

- Negeer bestand(en) globaal door het globale `.gitignore`-bestand bij te werken:

`git ignore {{bestandspatroon}} {{[-g|--global]}}`
