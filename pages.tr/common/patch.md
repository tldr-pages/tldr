# patch

> Bir dosyaya (ya da dosyalara) bir diff dosyasıyla yama uygula.
> Diff dosyalarının `diff` komutuyla oluşturulması gerektiğini unutma.
> Daha fazla bilgi için: <https://manned.org/patch>.

- Bir diff dosyasıyla yama uygula (dosya adları diff dosyasında yer almalıdır):

`patch {{[-i|--input]}} {{yama.diff}}`

- Belirli bir dosyaya yama uygula:

`patch {{[-i|--input]}} {{yama.diff}} {{yol/dosya}}`

- Bir dosyaya yama uygula ve sonucu başka bir dosyaya yaz:

`patch {{[-i|--input]}} {{yama.diff}} {{yol/girdi_dosyası}} {{[-o|--output]}} {{yol/çıktı_dosyası}}`

- Mevcut dizine yama uygula:

`patch {{[-i|--input]}} {{yama.diff}} {{[-p|--strip]}} 1`

- Bir yamanın tersini uygula:

`patch {{[-i|--input]}} {{yama.diff}} {{[-R|--reverse]}}`
