# git reauthor

> Wijzig gegevens van een auteursidentiteit. Omdat dit commando de Git-geschiedenis herschrijft, is de volgende keer bij het pushen `--force` nodig.
> Onderdeel van `git-extras`.
> Meer informatie: <https://github.com/tj/git-extras/blob/main/Commands.md#git-reauthor>.

- Wijzig het e-mailadres en de naam van een auteur in de hele Git-repository:

`git reauthor {{[-o|--old-email]}} {{old@example.com}} {{[-e|--correct-email]}} {{new@example.com}} {{[-n|--correct-name]}} "{{naam}}"`

- Wijzig het e-mailadres en de naam naar die in de Git-configuratie:

`git reauthor {{[-o|--old-email]}} {{old@example.com}} {{[-c|--use-config]}}`

- Wijzig het e-mailadres en de naam van alle commits, ongeacht de oorspronkelijke auteur:

`git reauthor {{[-a|--all]}} {{[-e|--correct-email]}} {{name@example.com}} {{[-n|--correct-name]}} {{naam}}`
