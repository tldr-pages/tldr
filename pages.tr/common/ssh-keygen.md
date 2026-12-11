# ssh-keygen

> Kimlik doğrulama, parolasız giriş ve diğer işler için kullanılan SSH anahtarları oluştur.
> Ayrıca bakınız: `ssh-copy-id`.
> Daha fazla bilgi için: <https://man.openbsd.org/ssh-keygen>.

- Etkileşimli olarak bir anahtar oluştur:

`ssh-keygen`

- Bir ed25519 anahtarını 32 tur anahtar türetme fonksiyonuyla oluştur ve belirli bir dosyaya kaydet:

`ssh-keygen -f {{~/.ssh/dosya_adı}} -t ed25519 -a 32`

- Yorum olarak e-posta içeren 4096 bitlik bir RSA anahtarı oluştur:

`ssh-keygen -t rsa -b 4096 -C "{{yorum|e_posta}}"`

- Bir sunucunun anahtarlarını `known_hosts` dosyasından kaldır (bilinen bir sunucunun anahtarı değiştiğinde işe yarar):

`ssh-keygen -R {{uzak_sunucu}}`

- Bir anahtarın parmak izini MD5 Hex biçiminde al:

`ssh-keygen -f {{~/.ssh/dosya_adı}} -l -E md5`

- Bir anahtarın parolasını değiştir:

`ssh-keygen -f {{~/.ssh/dosya_adı}} -p`

- Anahtar biçiminin türünü değiştir (örneğin OPENSSH biçiminden PEM'e), dosya yerinde yeniden yazılır:

`ssh-keygen -f {{~/.ssh/OpenSSH_özel_anahtarı}} -p -m PEM`

- Özel anahtardan açık anahtarı al:

`ssh-keygen -f {{~/.ssh/OpenSSH_özel_anahtarı}} -y`
