# git cherry-pick

> Pas de wijzigingen van bestaande commits toe op de huidige branch.
> Om wijzigingen op een andere branch toe te passen, gebruik je eerst `git checkout` om naar de gewenste branch te wisselen.
> Meer informatie: <https://git-scm.com/docs/git-cherry-pick>.

- Pas een commit toe op de huidige branch:

`git cherry-pick {{commit}}`

- Pas een reeks commits toe op de huidige branch (zie ook: `git rebase --onto`):

`git cherry-pick {{start_commit}}~..{{eind_commit}}`

- Pas meerdere (niet-opeenvolgende) commits toe op de huidige branch:

`git cherry-pick {{commit1 commit2 ...}}`

- Voeg de wijzigingen van een commit toe aan de werkmap zonder een commit aan te maken:

`git cherry-pick {{[-n|--no-commit]}} {{commit}}`

- Voeg een regel toe aan het commitbericht om aan te geven dat de commit is gecherry-picked:

`git cherry-pick -x {{commit}}`
