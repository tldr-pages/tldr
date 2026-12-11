# watch

> Bir programı belirli aralıklarla çalıştır ve çıktısını tam ekranda izle.
> Daha fazla bilgi için: <https://manned.org/watch>.

- Bir komutu tekrar tekrar çalıştır ve sonucunu göster:

`watch {{komut}}`

- Bir komutu her 60 saniyede bir yeniden çalıştır:

`watch {{[-n|--interval]}} 60 {{komut}}`

- Disk alanını izle, değişiklikleri ortaya çıktıkça vurgula:

`watch {{[-d|--differences]}} df`

- Bir boru hattını tekrar tekrar çalıştır ve sonucunu göster:

`watch "{{komut1}} | {{komut2}} | {{komut3}}"`

- Görünen çıktı değişirse `watch` komutundan çık:

`watch {{[-g|--chgexit]}} {{lsblk}}`

- Terminal kontrol karakterlerini yorumla:

`watch {{[-c|--color]}} {{ls --color=always}}`
