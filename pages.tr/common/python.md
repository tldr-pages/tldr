# python

> Python dili yorumlayıcısı.
> Daha fazla bilgi için: <https://docs.python.org/using/cmdline.html>.

- Bir REPL (etkileşimli kabuk) başlat:

`python`

- Belirli bir Python dosyasını çalıştır:

`python {{yol/dosya.py}}`

- Belirli bir Python dosyasını çalıştır ve ardından bir REPL başlat:

`python -i {{yol/dosya.py}}`

- Bir Python ifadesini çalıştır:

`python -c "{{ifade}}"`

- Belirtilen kütüphane modülünün betiğini çalıştır:

`python -m {{modül}} {{argümanlar}}`

- Bir paketi `pip` kullanarak kur:

`python -m pip install {{paket}}`

- Bir Python betiğinde etkileşimli olarak hata ayıkla:

`python -m pdb {{yol/dosya.py}}`

- Geçerli dizinde 8000 numaralı bağlantı noktasında yerleşik HTTP sunucusunu başlat:

`python -m http.server`
