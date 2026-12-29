# jj diffedit

> Werk de inhoudelijke wijzigingen in een revisie bij met een diff-editor.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-diffedit>.

- Bewerk de wijzigingen in de huidige revisie met een diff-editor:

`jj diffedit`

- Bewerk de wijzigingen in een opgegeven revisie:

`jj diffedit {{[-r|--revision]}} {{revset}}`

- Bewerk wijzigingen door een "van"-revisie met een "naar"-revisie te vergelijken:

`jj diffedit {{[-f|--from]}} {{van_revset}} {{[-t|--to]}} {{naar_revset}}`

- Bewerk alleen specifieke paden (paden die niet overeenkomen blijven ongewijzigd):

`jj diffedit {{filesets}}`

- Gebruik een specifieke diff-editor:

`jj diffedit --tool {{naam}}`

- Behoud de inhoud in plaats van de diff bij het rebasen van nakomelingen:

`jj diffedit --restore-descendants`
