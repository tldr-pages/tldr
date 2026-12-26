# gh pr create

> Beheer GitHub pull requests.
> Meer informatie: <https://cli.github.com/manual/gh_pr_create>.

- Maak interactief een pull request aan:

`gh pr {{[new|create]}}`

- Maak een pull request aan en bepaal de titel en beschrijving uit de commitberichten van de huidige branch:

`gh pr {{[new|create]}} {{[-f|--fill]}}`

- Maak een conceptpull request aan:

`gh pr {{[new|create]}} {{[-d|--draft]}}`

- Maak een pull request aan met opgave van de basisbranch, titel en beschrijving:

`gh pr {{[new|create]}} {{[-B|--base]}} {{basisbranch}} {{[-t|--title]}} "{{titel}}" {{[-b|--body]}} "{{inhoud}}"`

- Begin met het openen van een pull request in de standaardwebbrowser:

`gh pr {{[new|create]}} {{[-w|--web]}}`
