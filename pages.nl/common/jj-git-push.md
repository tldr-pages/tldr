# jj git push

> Push naar een Git-remote.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-git-push>.

- Push een bookmark naar een opgegeven remote:

`jj git push {{[-b|--bookmark]}} {{bookmark}} --remote {{remote}}`

- Push een nieuwe bookmark:

`jj git push {{[-b|--bookmark]}} {{bookmark}} {{[-N|--allow-new]}}`

- Push alle gevolgde bookmarks:

`jj git push --tracked`

- Push alle bookmarks (inclusief nieuwe bookmarks):

`jj git push --all`

- Push alle bookmarks die naar opgegeven revisies wijzen:

`jj git push {{[-r|--revisions]}} {{revset}}`

- Push wijzigingen/commits door nieuwe bookmarks aan te maken (het naamformaat volgt de instelling `templates.git_push_bookmark`, standaard `"push-" ++ change_id.short()`):

`jj git push {{[-c|--change]}} {{revset}}`

- Maak een bookmark met een opgegeven naam voor een revisie en push deze naar de remote:

`jj git push --named {{naam}}={{revisie}}`
