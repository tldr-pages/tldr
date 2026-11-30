# git pull

> Uzak bir depodan dal getir ve yerel depo ile birleştir.
> Daha fazla bilgi için: <https://git-scm.com/docs/git-pull>.

- Varsayılan uzak depodan değişiklikleri indir ve birleştir:

`git pull`

- Varsayılan uzak depodan değişiklikleri indir ve yerel commit'leri onların üzerine tekrar temelle:

`git pull {{[-r|--rebase]}}`

- Belirtilen uzak depodan değişiklikleri indir:

`git pull {{uzak_bağlantı}}`

- Belirtilen uzak depodan ve daldan değişiklikleri indir, ve sonra onları `HEAD` ile birleştir:

`git pull {{uzak_bağlantı}} {{dal}}`
