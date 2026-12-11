# sha256sum

> SHA256 kriptografik sağlama toplamlarını hesapla.
> Daha fazla bilgi için: <https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html>.

- Bir veya daha fazla dosyanın SHA256 sağlama toplamını hesapla:

`sha256sum {{yol/dosya1 yol/dosya2 ...}}`

- SHA256 sağlama toplamlarının listesini hesapla ve bir dosyaya kaydet:

`sha256sum {{yol/dosya1 yol/dosya2 ...}} >{{yol/dosya.sha256}}`

- Standart girdiden (`stdin`) SHA256 sağlama toplamı hesapla:

`{{komut}} | sha256sum`

- SHA256 sağlama toplamları ve dosya adları içeren bir dosyayı oku ve tüm dosyaların sağlama toplamlarının eşleştiğini doğrula:

`sha256sum {{[-c|--check]}} {{yol/dosya.sha256}}`

- Yalnızca eksik dosyalar için ya da doğrulama başarısız olduğunda mesaj göster:

`sha256sum {{[-c|--check]}} --quiet {{yol/dosya.sha256}}`

- Eksik dosyaları yok sayarak yalnızca doğrulama başarısız olduğunda mesaj göster:

`sha256sum --ignore-missing {{[-c|--check]}} --quiet {{yol/dosya.sha256}}`

- Bir dosyanın bilinen SHA256 sağlama toplamını denetle:

`echo {{dosyanın_bilinen_sha256_sağlama_toplamı}} {{yol/dosya}} | sha256sum {{[-c|--check]}}`
