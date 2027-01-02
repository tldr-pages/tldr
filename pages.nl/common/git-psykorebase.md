# git psykorebase

> Rebase een branch bovenop een andere met een samenvoegingscommit, waarbij conflicten maar één keer opgelost hoeven te worden.
> Onderdeel van `git-extras`.
> Meer informatie: <https://manned.org/git-psykorebase>.

- Rebase de huidige branch bovenop een andere met een samenvoegingscommit en slechts één conflictafhandeling:

`git psykorebase {{upstream_branch}}`

- Ga verder nadat de conflicten zijn afgehandeld:

`git psykorebase --continue`

- Geef de te rebasen branch op:

`git psykorebase {{upstream_branch}} {{doelbranch}}`
