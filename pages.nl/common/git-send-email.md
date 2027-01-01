# git send-email

> Verstuur een verzameling patches als e-mails.
> Patches kunnen worden opgegeven als bestanden, mappen of een revisielijst.
> Meer informatie: <https://git-scm.com/docs/git-send-email>.

- Verstuur de laatste commit in de huidige branch interactief:

`git send-email -1`

- Verstuur een opgegeven commit:

`git send-email -1 {{commit}}`

- Verstuur meerdere (bijv. 10) commits in de huidige branch:

`git send-email {{-10}}`

- Verstuur een inleidend e-mailbericht voor de patchreeks:

`git send-email -{{aantal_commits}} --compose`

- Bekijk en bewerk het e-mailbericht voor elke patch die je gaat versturen:

`git send-email -{{aantal_commits}} --annotate`
