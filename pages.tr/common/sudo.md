# sudo

> Tek bir komutu süper kullanıcı veya başka bir kullanıcı olarak çalıştır.
> Ayrıca bakınız: `pkexec`, `run0`, `doas`.
> Daha fazla bilgi için: <https://www.sudo.ws/sudo.html>.

- Bir komutu süper kullanıcı olarak çalıştır:

`sudo {{less /var/log/syslog}}`

- Bir dosyayı varsayılan düzenleyicinle süper kullanıcı olarak düzenle:

`sudo {{[-e|--edit]}} {{/etc/fstab}}`

- Bir komutu başka bir kullanıcı ve/veya grup olarak çalıştır:

`sudo {{[-u|--user]}} {{kullanıcı}} {{[-g|--group]}} {{grup}} {{id -a}}`

- Son komutu başına `sudo` ekleyerek yinele (yalnızca Bash, Zsh vb. kabuklarda):

`sudo !!`

- Varsayılan kabuğu süper kullanıcı yetkileriyle başlat ve oturum açmaya özgü dosyaları (`.profile`, `.bash_profile` vb.) çalıştır:

`sudo {{[-i|--login]}}`

- Varsayılan kabuğu, ortamı değiştirmeden süper kullanıcı yetkileriyle başlat:

`sudo {{[-s|--shell]}}`

- Varsayılan kabuğu belirtilen kullanıcı olarak başlat; kullanıcının ortamını yükle ve oturum açmaya özgü dosyaları (`.profile`, `.bash_profile` vb.) oku:

`sudo {{[-i|--login]}} {{[-u|--user]}} {{kullanıcı}}`

- Komutu çalıştıran kullanıcı için izin verilen (ve yasaklanan) komutları daha uzun biçimde listele:

`sudo {{[-ll|--list --list]}}`
