# git guilt

> Toon het totale aantal blame-regels voor bestanden met niet-gestagede wijzigingen of bereken de verandering in blame tussen twee revisies.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-guilt>.

- Toon het totale aantal blame-regels:

`git guilt`

- Bereken de verandering in blame tussen twee revisies:

`git guilt {{eerste_revisie}} {{laatste_revisie}}`

- Toon e-mailadressen van auteurs in plaats van namen:

`git guilt {{[-e|--email]}}`

- Negeer wijzigingen die alleen witruimte betreffen bij het toewijzen van blame:

`git guilt {{[-w|--ignore-whitespace]}}`

- Bepaal de blame-delta over de afgelopen drie weken:

`git guilt 'git log --until "3 weeks ago" --format "%H" {{[-n|--max-count]}} 1'`

- Bepaal de blame-delta over de afgelopen drie weken (Git 1.8.5+):

`git guilt @{3.weeks.ago}`
