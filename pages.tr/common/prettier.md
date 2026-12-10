# prettier

> JavaScript, JSON, CSS, YAML ve daha fazlası için kendi kuralları olan bir kod biçimlendirici.
> Daha fazla bilgi için: <https://prettier.io/docs/cli>.

- Bir dosyayı biçimlendir ve sonucu `stdout`'a yazdır:

`prettier {{yol/dosya}}`

- Belirli bir dosyanın biçimlendirilip biçimlendirilmediğini kontrol et:

`prettier --check {{yol/dosya}}`

- Belirli bir yapılandırma dosyasıyla çalıştır:

`prettier --config {{yol/yapılandırma_dosyası}} {{yol/dosya}}`

- Bir dosyayı veya dizini biçimlendir ve orijinalinin yerine yaz:

`prettier --write {{yol/dosya_veya_dizin}}`

- Dosyaları veya dizinleri tek tırnak kullanarak ve sondaki virgülleri kaldırarak özyinelemeli biçimlendir:

`prettier --single-quote --trailing-comma {{none}} --write {{yol/dosya_veya_dizin}}`

- JavaScript ve TypeScript dosyalarını özyinelemeli biçimlendir ve orijinallerinin yerine yaz:

`prettier --write "**/*.{js,jsx,ts,tsx}"`
