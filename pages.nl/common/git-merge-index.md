# git merge-index

> Voer een merge-programma uit op bestanden die moeten worden samengevoegd.
> Meer informatie: <https://git-scm.com/docs/git-merge-index>.

- Voeg alle bestanden die opgelost moeten worden samen met de standaardhelper:

`git merge-index git-merge-one-file -a`

- Voeg een specifiek bestand samen:

`git merge-index git-merge-one-file -- {{pad/naar/bestand}}`

- Voeg meerdere bestanden samen en ga door bij fouten:

`git merge-index -o git-merge-one-file -- {{pad/naar/bestand1 pad/naar/bestand2 ...}}`

- Voeg alle bestanden stilletjes samen met een eigen programma:

`git merge-index -q {{merge_programma}} -a`

- Bekijk de merge-invoer van een bestand met `cat`:

`git merge-index cat -- {{pad/naar/bestand}}`
