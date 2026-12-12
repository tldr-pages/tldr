# git

> Dağıtık sürüm kontrol sistemi.
> `commit`, `add`, `branch`, `switch`, `push` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://git-scm.com/docs/git>.

- Boş bir Git deposu oluştur:

`git init`

- İnternetteki uzak bir Git deposunu klonla:

`git clone {{https://example.com/repo.git}}`

- Yerel deponun durumunu görüntüle:

`git status`

- Tüm değişiklikleri commit için sahnele:

`git add {{[-A|--all]}}`

- Değişiklikleri sürüm geçmişine commit'le:

`git commit {{[-m|--message]}} {{mesaj_metni}}`

- Yerel commit'leri uzak depoya gönder:

`git push`

- Uzak depoda yapılan değişiklikleri çek:

`git pull`

- Her şeyi son commit'teki haline geri döndür:

`git reset --hard; git clean {{[-f|--force]}}`
