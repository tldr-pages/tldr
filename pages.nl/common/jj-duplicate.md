# jj duplicate

> Maak nieuwe wijzigingen met dezelfde inhoud als bestaande wijzigingen.
> Meer informatie: <https://docs.jj-vcs.dev/latest/cli-reference/#jj-duplicate>.

- Dupliceer de huidige revisie op zijn bestaande bovenliggende revisie:

`jj duplicate`

- Dupliceer een specifieke revisie op zijn bestaande bovenliggende revisie:

`jj duplicate {{revset}}`

- Dupliceer een revisie op een andere bovenliggende revisie:

`jj duplicate {{[-d|--destination]}} {{dest_revset}} {{revset}}`

- Dupliceer een revisie en voeg deze in na andere revisie(s):

`jj duplicate {{[-A|--insert-after]}} {{after_revset}} {{revset}}`

- Dupliceer een revisie en voeg deze in vóór andere revisie(s):

`jj duplicate {{[-B|--insert-before]}} {{before_revset}} {{revset}}`

- Dupliceer op meerdere bovenliggende revisies (maakt een merge-commit):

`jj duplicate {{[-d|--destination]}} {{destination1}} {{[-d|--destination]}} {{destination2}} {{revset}}`

- Dupliceer meerdere revisies:

`jj duplicate {{revset1 revset2 ...}}`
