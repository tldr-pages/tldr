# git am

> Pas patchbestanden toe en maak een commit. Handig bij het ontvangen van commits via e-mail.
> Zie ook: `git format-patch`.
> Meer informatie: <https://git-scm.com/docs/git-am>.

- Pas wijzigingen uit een lokaal patchbestand toe en commit ze:

`git am {{pad/naar/bestand.patch}}`

- Pas wijzigingen uit een extern patchbestand toe en commit ze:

`curl {{[-L|--location]}} {{https://example.com/file.patch}} | git am`

- Breek het toepassen van een patchbestand af:

`git am --abort`

- Pas zoveel mogelijk van een patchbestand toe en sla mislukte hunks op in reject-bestanden:

`git am --reject {{pad/naar/bestand.patch}}`
