# pbcopy

> `stdin`'den gelen veriyi panoya kopyala.
> Klavyede `<Cmd c>` tuşlarına basmaya benzer.
> Daha fazla bilgi için: <https://keith.github.io/xcode-man-pages/pbcopy.1.html>.

- Belirli bir dosyanın içeriğini panoya koy:

`pbcopy <{{yol/dosya}}`

- Belirli bir komutun çıktısını panoya koy:

`find . -type f -name "*.png" | pbcopy`
