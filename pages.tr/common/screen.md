# screen

> Uzak bir sunucuda bir oturumu açık tut. Tek bir SSH bağlantısıyla birden fazla pencere yönet.
> Ayrıca bakınız: `tmux`, `zellij`, `herdr`.
> Daha fazla bilgi için: <https://manned.org/screen>.

- Yeni bir screen oturumu başlat:

`screen`

- Adlandırılmış yeni bir screen oturumu başlat:

`screen -S {{oturum_adı}}`

- Yeni bir arka plan oturumu başlat ve çıktıyı `screenlog.x` dosyasına kaydet:

`screen -dmLS {{oturum_adı}} {{komut}}`

- Açık screen oturumlarını göster:

`screen -ls`

- Açık bir screen oturumuna yeniden bağlan:

`screen -r {{oturum_adı}}`

- Bir screen oturumunun içindeyken oturumdan ayrıl:

`<Ctrl a><d>`

- Geçerli screen oturumunu sonlandır:

`<Ctrl a><k>`

- Ayrılmış bir screen oturumunu sonlandır:

`screen -X -S {{oturum_adı}} quit`
