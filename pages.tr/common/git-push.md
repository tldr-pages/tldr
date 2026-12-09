# git push

> Commit'leri uzak depoya yolla.
> Daha fazla bilgi için: <https://git-scm.com/docs/git-push>.

- Mevcut daldaki yerel değişiklikleri onun uzak eşine gönder:

`git push`

- Belirtilen yerel daldaki değişiklikleri onun uzak eşine gönder:

`git push {{uzak_bağlantı}} {{yerel_dal}}`

- Belirtilen yerel daldaki değişiklikleri onun uzak eşine gönder ve uzak dalı yerel dalın varsayılan push/pull hedefi olarak ayarla:

`git push {{[-u|--set-upstream]}} {{uzak_bağlantı}} {{yerel_dal}}`

- Belirtilen yerel daldaki değişiklikleri belirtilen uzak dala gönder:

`git push {{uzak_bağlantı}} {{yerel_dal}}:{{uzak_dal}}`

- Tüm yerel dallardaki değişiklikleri belirtilen uzak depodaki eşlerine gönder:

`git push --all {{uzak_bağlantı}}`

- Uzak depodaki bir dalı sil:

`git push {{uzak_bağlantı}} {{[-d|--delete]}} {{uzak_dal}}`

- Yerel eşi olmayan uzak dalları sil:

`git push --prune {{uzak_bağlantı}}`

- Henüz uzak depoda olmayan etiketleri yayınla:

`git push --tags`
