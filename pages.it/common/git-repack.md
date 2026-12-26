# git repack

> Comprimi gli oggetti decompressi in un repository Git.
> Maggiori informazioni: <https://git-scm.com/docs/git-repack>.

- Comprimi gli oggetti decompressi nella directory corrente:

`git repack`

- Rimuovi gli oggetti ridondanti dopo la compressione:

`git repack -d`

- Ricomprimi tutti gli oggetti in un unico pacchetto:

`git repack -a`

- Limita la ricompressione ai soli oggetti locali:

`git repack -l`
