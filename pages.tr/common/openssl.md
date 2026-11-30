# openssl

> OpenSSL kriptografi araç takımı.
> `req` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://docs.openssl.org/master/man1/openssl/>.

- Bir özel anahtar oluştur ve çıktı dosyasını AES-256 ile şifrele:

`openssl genpkey -algorithm {{rsa|ed25519|...}} -out {{yol/özel.key}} -aes256`

- Karşılık gelen açık anahtarı `rsa` kullanarak `özel.key` özel anahtarından oluştur:

`openssl rsa -in {{yol/özel.key}} -pubout -out {{yol/açık.key}}`

- Belirtilen gün sayısı (365) boyunca geçerli, kendinden imzalı bir sertifika oluştur:

`openssl req -new -x509 -key {{yol/özel.key}} -out {{yol/sertifika.crt}} -days 365`

- Bir sertifikayı `.pem` ya da `.der` biçimine dönüştür:

`openssl x509 -in {{yol/sertifika.crt}} -out {{yol/sertifika}}.{{pem|der}} -outform {{pem|der}}`

- Sertifika ayrıntılarını incele:

`openssl x509 -in {{yol/sertifika.crt}} -text -noout`

- Bir sertifika imzalama isteği (CSR) oluştur:

`openssl req -new -key {{yol/özel.key}} -out {{yol/istek.csr}}`

- Yardımı görüntüle:

`openssl help`

- Sürümü görüntüle:

`openssl version`
