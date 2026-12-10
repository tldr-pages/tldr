# scp

> Güvenli kopyalama.
> SSH üzerinden Secure Copy Protocol kullanarak sunucular arasında dosya kopyala.
> Daha fazla bilgi için: <https://man.openbsd.org/scp>.

- Yerel bir dosyayı uzak bir sunucuya kopyala:

`scp {{yol/yerel_dosya}} {{uzak_sunucu}}:{{yol/uzak_dosya}}`

- Uzak sunucuya bağlanırken belirli bir port kullan:

`scp -P {{port}} {{yol/yerel_dosya}} {{uzak_sunucu}}:{{yol/uzak_dosya}}`

- Uzak bir sunucudaki bir dosyayı yerel bir dizine kopyala:

`scp {{uzak_sunucu}}:{{yol/uzak_dosya}} {{yol/yerel_dizin}}`

- Uzak bir sunucudaki bir dizinin içeriğini yerel bir dizine özyinelemeli olarak kopyala:

`scp -r {{uzak_sunucu}}:{{yol/uzak_dizin}} {{yol/yerel_dizin}}`

- Bir dosyayı iki uzak sunucu arasında, aktarımı yerel makine üzerinden yaparak kopyala:

`scp -3 {{sunucu1}}:{{yol/uzak_dosya}} {{sunucu2}}:{{yol/uzak_dizin}}`

- Uzak sunucuya bağlanırken belirli bir kullanıcı adı kullan:

`scp {{yol/yerel_dosya}} {{uzak_kullanıcı_adı}}@{{uzak_sunucu}}:{{yol/uzak_dizin}}`

- Uzak sunucuda kimlik doğrulama için belirli bir SSH özel anahtarı kullan:

`scp -i {{~/.ssh/özel_anahtar}} {{yol/yerel_dosya}} {{uzak_sunucu}}:{{yol/uzak_dosya}}`

- Uzak sunucuya bağlanırken belirli bir proxy kullan:

`scp -J {{proxy_kullanıcı_adı}}@{{proxy_sunucusu}} {{yol/yerel_dosya}} {{uzak_sunucu}}:{{yol/uzak_dosya}}`
