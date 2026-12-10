# nano

> Metin düzenleyici. Geliştirilmiş bir `pico` klonu.
> Ayrıca bakınız: `pico`, `rnano`.
> Daha fazla bilgi için: <https://nano-editor.org/dist/latest/nano.html>.

- Belirli dosyaları aç; bir dosya kapatılınca sıradakine geç:

`nano {{yol/dosya1 yol/dosya2 ...}}`

- Düzenleyiciyi yapılandırma dosyalarını kullanmadan başlat:

`nano {{[-I|--ignorercfiles]}}`

- Bir dosyayı aç ve imleci belirli bir satır ve sütuna konumlandır:

`nano +{{satır}},{{sütun}} {{yol/dosya}}`

- Bir dosyayı aç ve yumuşak satır kaydırmayı etkinleştir:

`nano {{[-S|--softwrap]}} {{yol/dosya}}`

- Bir dosyayı aç ve yeni satırları önceki satırın girintisine göre girintile:

`nano {{[-i|--autoindent]}} {{yol/dosya}}`

- Bir dosyayı aç ve kaydederken bir yedek dosya (`yol/dosya~`) oluştur:

`nano {{[-B|--backup]}} {{yol/dosya}}`

- Bir dosyayı kısıtlı modda aç (yani komut satırında belirtilmeyen dosyalara okuma/yazma yapma):

`nano {{[-R|--restricted]}} {{yol/dosya}}`

- Nano'dan çık:

`<Ctrl x>`
