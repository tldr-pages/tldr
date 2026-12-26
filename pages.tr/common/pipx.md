# pipx

> Python uygulamalarını yalıtılmış ortamlarda kurar ve çalıştırır.
> Daha fazla bilgi için: <https://manned.org/pipx>.

- Bir uygulamayı geçici bir sanal ortamda çalıştır:

`pipx run {{pycowsay}} {{moo}}`

- Bir paketi sanal ortama kur ve komutlarını `PATH` üzerinden erişilebilir hâle getir:

`pipx install {{package}}`

- Bir paketi kaldır:

`pipx uninstall {{package}}`

- Kurulu paketleri listele:

`pipx list`

- Paket adı ile komut adı farklı olan bir uygulamayı geçici bir sanal ortamda çalıştır:

`pipx run --spec {{httpx-cli}} {{httpx}} {{http://www.github.com}}`

- Mevcut bir sanal ortama bağımlılık ekle:

`pipx inject {{package}} {{dependency1 dependency2 ...}}`

- Bir paketi `pip` seçenekleriyle kur:

`pipx install --pip-args='{{pip-args}}' {{package}}`

- Kurulu tüm paketleri güncelle, kaldır veya yeniden kur:

`pipx {{upgrade-all|uninstall-all|reinstall-all}}`
