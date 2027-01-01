# git rebase

> Pas commits van de ene branch opnieuw toe bovenop een andere branch.
> Wordt vaak gebruikt om een hele branch naar een andere basis te "verplaatsen", waarbij kopieën van de commits op de nieuwe locatie worden gemaakt.
> Meer informatie: <https://git-scm.com/docs/git-rebase>.

- Rebase de huidige branch bovenop een andere opgegeven branch:

`git rebase {{nieuwe_basisbranch}}`

- Start een interactieve rebase, waarmee commits opnieuw geordend, weggelaten, gecombineerd of gewijzigd kunnen worden:

`git rebase {{[-i|--interactive]}} {{doel_basisbranch_of_commit_hash}}`

- Ga verder met een rebase die door een mislukte samenvoeging is onderbroken, nadat je de conflicterende bestanden hebt bewerkt:

`git rebase --continue`

- Ga verder met een rebase die door mergeconflicten is gepauzeerd door de conflicterende commit over te slaan:

`git rebase --skip`

- Breek een lopende rebase af (bijv. als deze door een mergeconflict is onderbroken):

`git rebase --abort`

- Verplaats een deel van de huidige branch naar een nieuwe basis, met opgave van de oude basis om vanaf te beginnen:

`git rebase --onto {{nieuwe_basis}} {{oude_basis}}`

- Pas de laatste 5 commits ter plaatse opnieuw toe en stop zodat ze opnieuw geordend, weggelaten, gecombineerd of gewijzigd kunnen worden:

`git rebase {{[-i|--interactive]}} HEAD~5`

- Los conflicten automatisch op door de versie van de werkbranch te kiezen (het trefwoord `theirs` heeft in dit geval een omgekeerde betekenis):

`git rebase {{[-X|--strategy-option]}} theirs {{branch_naam}}`
