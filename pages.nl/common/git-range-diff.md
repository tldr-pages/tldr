# git range-diff

> Vergelijk twee commitreeksen (bijv. twee versies van een branch).
> Meer informatie: <https://git-scm.com/docs/git-range-diff>.

- Vergelijk de wijzigingen van twee afzonderlijke commits:

`git range-diff {{commit_1}}^! {{commit_2}}^!`

- Vergelijk de wijzigingen van ours en theirs vanaf hun gemeenschappelijke voorouder, bijv. na een interactieve rebase:

`git range-diff {{theirs}}...{{ours}}`

- Vergelijk de wijzigingen van twee commitreeksen, bijv. om te controleren of conflicten correct zijn opgelost bij het rebasen van commits van `base1` naar `base2`:

`git range-diff {{base1}}..{{rev1}} {{base2}}..{{rev2}}`
