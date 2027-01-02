# jj gerrit

> Werk samen met Gerrit om wijzigingen te uploaden voor codereview, of werk bestaande wijzigingen bij.
> Zie ook: `jj git push`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-gerrit-upload>.

- Upload de huidige wijziging (of de bovenliggende als de werkkopie geen beschrijving heeft):

`jj gerrit upload`

- Upload een specifieke revisie:

`jj gerrit upload {{[-r|--revision]}} {{revset}}`

- Upload meerdere specifieke revsets:

`jj gerrit upload {{[-r|--revision]}} {{revset1}} {{[-r|--revision]}} {{revset2}}`

- Upload een revisie die gericht is op een specifieke externe branch om samen te voegen:

`jj gerrit upload {{[-r|--revision]}} {{revset}} {{[-b|--remote-branch]}} {{branch}}`

- Upload naar een specifieke Gerrit-remote:

`jj gerrit upload --remote {{remote}}`

- Upload en voeg reviewers en CC-ontvangers toe via e-mail (de opties kunnen herhaald worden):

`jj gerrit upload --reviewer {{reviewer@example.com}} --cc {{cc@example.com}}`

- Upload en onderdruk niet-essentiële uitvoer:

`jj gerrit upload --quiet`

- Simuleer een upload en toon wat er geüpload zou worden zonder te pushen naar Gerrit:

`jj gerrit upload {{[-n|--dry-run]}}`
