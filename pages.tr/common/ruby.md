# ruby

> Ruby programlama dili yorumlayıcısı.
> Ayrıca bakınız: `gem`, `bundler`, `rake`, `irb`, `ri`.
> Daha fazla bilgi için: <https://manned.org/ruby>.

- Bir Ruby betiği çalıştır:

`ruby {{yol/betik.rb}}`

- Komut satırında tek bir Ruby komutu çalıştır:

`ruby -e "{{komut}}"`

- Bir Ruby betiğinde sözdizimi hatası olup olmadığını denetle:

`ruby -c {{yol/betik.rb}}`

- Geçerli dizinde 8080 numaralı bağlantı noktasında yerleşik HTTP sunucusunu başlat:

`ruby -run -e httpd`

- Bir Ruby yürütülebilir dosyasını, bağlı olduğu kütüphaneyi kurmadan yerel olarak çalıştır:

`ruby -I {{yol/kütüphane_klasörü}} -r {{kütüphane_require_adı}} {{yol/bin_klasörü/bin_adı}}`

- Sürümü görüntüle:

`ruby {{[-v|--version]}}`
