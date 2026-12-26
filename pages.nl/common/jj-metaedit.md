# jj metaedit

> Wijzig de metadata van een revisie zonder de inhoud te veranderen.
> Zie ook: `jj describe`.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-metaedit>.

- Werk de auteur van de werkkopie-commit bij naar de ingestelde gebruiker:

`jj metaedit --update-author`

- Stel een specifieke auteur in op de werkkopie-commit:

`jj metaedit --author "{{naam}} <{{e-mail}}>"`

- Werk de auteursdatum van een revisie bij naar het huidige tijdstip:

`jj metaedit --update-author-timestamp {{[-r|--revision]}} {{revset}}`

- Stel de auteursdatum van een revisie in op een specifiek tijdstip:

`jj metaedit --author-timestamp {{tijdstip}} {{[-r|--revision]}} {{revset}}`

- Werk de wijzigingsbeschrijving van een revisie bij zonder een editor te openen:

`jj metaedit {{[-m|--message]}} {{bericht}} {{[-r|--revision]}} {{revset}}`

- Genereer een nieuwe change-ID voor een revisie:

`jj metaedit --update-change-id {{[-r|--revision]}} {{revset}}`

- Forceer het herschrijven van een commit en werk de gegevens en het tijdstip van de committer bij:

`jj metaedit --force-rewrite {{[-r|--revision]}} {{revset}}`

- Werk de auteur van meerdere revisies bij naar de ingestelde gebruiker:

`jj metaedit --update-author {{revset1}} {{revset2}}`
