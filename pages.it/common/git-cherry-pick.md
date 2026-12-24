# git cherry-pick

> Applica al ramo corrente le modifiche introdotte da commit esistenti.
> Per applicare le modifiche a un altro ramo, usa prima `git checkout` per passare al ramo desiderato.
> Maggiori informazioni: <https://git-scm.com/docs/git-cherry-pick>.

- Applica un commit al ramo corrente:

`git cherry-pick {{commit}}`

- Applica una sequenza di commit al ramo corrente (vedi anche: `git rebase --onto`):

`git cherry-pick {{commit_iniziale}}~..{{commit_finale}}`

- Applica più commit (non sequenziali) al ramo corrente:

`git cherry-pick {{commit1 commit2 ...}}`

- Aggiungi le modifiche introdotte da un commit alla directory di lavoro, senza creare un commit:

`git cherry-pick {{[-n|--no-commit]}} {{commit}}`

- Aggiungi una riga al messaggio di commit per indicare che il commit è stato ottenuto con cherry-pick:

`git cherry-pick -x {{commit}}`
