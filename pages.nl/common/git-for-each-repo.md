# git for-each-repo

> Voer een Git-commando uit op een lijst van repositories.
> Opmerking: Dit commando is experimenteel en kan veranderen.
> Meer informatie: <https://git-scm.com/docs/git-for-each-repo>.

- Voer onderhoud uit op elke repository in de lijst die is opgeslagen in de gebruikersconfiguratievariabele `maintenance.repo`:

`git for-each-repo --config maintenance.repo {{maintenance run}}`

- Voer `git pull` uit op elke repository die in een globale configuratievariabele staat:

`git for-each-repo --config {{globale_configuratievariabele}} {{pull}}`
