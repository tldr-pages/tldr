# gh pr checks

> Bir GitHub çekme isteği için CI kontrollerini görüntüle.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh_pr_checks>.

- Geçerli dalın çekme isteği için kontrolleri göster:

`gh pr checks`

- Belirli bir çekme isteği için kontrolleri göster:

`gh pr checks {{pr_numarası}}`

- Kontrolleri izle ve tamamlanana kadar gerçek zamanlı olarak güncelle:

`gh pr checks {{pr_numarası}} --watch`

- Yalnızca zorunlu kontrolleri göster:

`gh pr checks {{pr_numarası}} --required`
