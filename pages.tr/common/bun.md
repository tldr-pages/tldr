# bun

> JavaScript çalışma ortamı ve araç seti.
> Bir paketleyici, bir test çalıştırıcı ve bir paket yöneticisi içerir.
> Daha fazla bilgi için: <https://bun.com/docs>.

- Geçerli dizinde yeni bir Bun projesi oluştur:

`bun init`

- Bir JavaScript dosyasını veya bir `package.json` betiğini çalıştır:

`bun run {{yol/dosya|betik_adı}}`

- Birim testlerini çalıştır:

`bun test`

- Bağımlılık olarak `package.json` dosyasında listelenen tüm paketleri indir ve kur:

`bun {{[i|install]}}`

- Bir bağımlılığı `package.json` dosyasına ekle:

`bun {{[a|add]}} {{modül_adı}}`

- Bir bağımlılığı `package.json` dosyasından kaldır:

`bun {{[rm|remove]}} {{modül_adı}}`

- Bir REPL (etkileşimli kabuk) başlat:

`bun repl`

- Bun'ı en son sürüme yükselt:

`bun upgrade`
