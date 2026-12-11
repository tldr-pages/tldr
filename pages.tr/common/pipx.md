# pipx

> Python uygulamalarını yalıtılmış ortamlarda kur ve çalıştır.
> Daha fazla bilgi için: <https://manned.org/pipx>.

- Bir uygulamayı geçici bir sanal ortamda çalıştır:

`pipx run {{pycowsay}} {{moo}}`

- Bir paketi sanal ortama kur ve giriş noktalarını yola (PATH) ekle:

`pipx install {{paket}}`

- Bir paketi kaldır:

`pipx uninstall {{paket}}`

- Kurulu paketleri listele:

`pipx list`

- Paket adı yürütülebilir dosyanın adından farklı olan bir uygulamayı geçici bir sanal ortamda çalıştır:

`pipx run --spec {{httpx-cli}} {{httpx}} {{http://www.github.com}}`

- Var olan bir sanal ortama bağımlılık ekle:

`pipx inject {{paket}} {{bağımlılık1 bağımlılık2 ...}}`

- Bir paketi pip argümanlarıyla sanal ortama kur:

`pipx install --pip-args='{{pip_argümanları}}' {{paket}}`

- Kurulu tüm paketleri yükselt/yeniden kur/kaldır:

`pipx {{upgrade-all|uninstall-all|reinstall-all}}`
