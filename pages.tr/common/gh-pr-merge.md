# gh pr merge

> Bir GitHub çekme isteğini birleştir.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh_pr_merge>.

- Mevcut dalla ilişkili çekme isteğini etkileşimli olarak birleştir:

`gh pr merge`

- Mevcut dalı belirtilen çekme isteğine birleştir:

`gh pr merge {{pr_numarası}} {{[-m|--merge]}}`

- Bir çekme isteğini squash yöntemiyle birleştir, ardından dalı sil:

`gh pr merge {{pr_numarası}} {{[-sd|--squash --delete-branch]}}`

- Rebase yöntemiyle birleştir:

`gh pr merge {{pr_numarası}} {{[-r|--rebase]}}`

- Otomatik birleştirmeyi etkinleştir (squash):

`gh pr merge {{pr_numarası}} --auto {{[-s|--squash]}}`

- Yönetici ayrıcalıklarıyla birleştir (izin veriliyorsa):

`gh pr merge {{pr_numarası}} --admin`
