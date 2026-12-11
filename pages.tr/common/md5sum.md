# md5sum

> MD5 kriptografik sağlama toplamlarını hesapla.
> Daha fazla bilgi için: <https://www.gnu.org/software/coreutils/manual/html_node/md5sum-invocation.html>.

- Bir veya daha fazla dosyanın MD5 sağlama toplamını hesapla:

`md5sum {{yol/dosya1 yol/dosya2 ...}}`

- MD5 sağlama toplamlarının listesini hesapla ve bir dosyaya kaydet:

`md5sum {{yol/dosya1 yol/dosya2 ...}} >{{yol/dosya.md5}}`

- Standart girdiden (`stdin`) MD5 sağlama toplamı hesapla:

`{{komut}} | md5sum`

- MD5 sağlama toplamları ve dosya adları içeren bir dosyayı oku ve tüm dosyaların sağlama toplamlarının eşleştiğini doğrula:

`md5sum {{[-c|--check]}} {{yol/dosya.md5}}`

- Yalnızca eksik dosyalar için ya da doğrulama başarısız olduğunda mesaj göster:

`md5sum {{[-c|--check]}} --quiet {{yol/dosya.md5}}`

- Eksik dosyaları yok sayarak yalnızca doğrulama başarısız olduğunda mesaj göster:

`md5sum --ignore-missing {{[-c|--check]}} --quiet {{yol/dosya.md5}}`

- Bir dosyanın bilinen MD5 sağlama toplamını denetle:

`echo {{dosyanın_bilinen_md5_sağlama_toplamı}} {{yol/dosya}} | md5sum {{[-c|--check]}}`
