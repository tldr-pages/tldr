# git symbolic-ref

> Lees, wijzig of verwijder bestanden waarin referenties zijn opgeslagen.
> Meer informatie: <https://git-scm.com/docs/git-symbolic-ref>.

- Sla een referentie op onder een naam:

`git symbolic-ref refs/{{naam}} {{ref}}`

- Sla een referentie op onder een naam en voeg een bericht met de reden van de update toe:

`git symbolic-ref -m "{{bericht}}" refs/{{naam}} refs/heads/{{branch_naam}}`

- Lees een referentie op naam:

`git symbolic-ref refs/{{naam}}`

- Verwijder een referentie op naam:

`git symbolic-ref {{[-d|--delete]}} refs/{{naam}}`

- Verberg voor scripts fouten met `--quiet` en gebruik `--short` om te vereenvoudigen ("refs/heads/X" wordt afgedrukt als "X"):

`git symbolic-ref {{[-q|--quiet]}} --short refs/{{naam}}`
