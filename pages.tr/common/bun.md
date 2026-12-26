# bun

> JavaScript çalışma ortamı ve araç takımı.
> Bir kod paketleyicisi, test çalıştırıcısı ve paket yöneticisi içerir.
> Daha fazla bilgi için: <https://bun.com/docs>.

- Geçerli dizinde yeni bir Bun projesi oluştur:

`bun init`

- Bir JavaScript dosyası veya `package.json` betiği çalıştır:

`bun run {{path/to/file|script_name}}`

- Birim testlerini çalıştır:

`bun test`

- `package.json` dosyasında bağımlılık olarak listelenen tüm paketleri indir ve kur:

`bun {{[i|install]}}`

- `package.json` dosyasına bir bağımlılık ekle:

`bun {{[a|add]}} {{module_name}}`

- `package.json` dosyasından bir bağımlılığı kaldır:

`bun {{[rm|remove]}} {{module_name}}`

- Etkileşimli bir kabuk (REPL) başlat:

`bun repl`

- Bun’ı en son sürüme yükselt:

`bun upgrade`
