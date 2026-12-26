# pio run

> PlatformIO proje hedeflerini çalıştır.
> Daha fazla bilgi için: <https://docs.platformio.org/en/latest/core/userguide/cmd_run.html>.

- Kullanılabilir tüm proje hedeflerini listele:

`pio run --list-targets`

- Belirli bir ortamın kullanılabilir tüm proje hedeflerini listele:

`pio run --list-targets {{[-e|--environment]}} {{ortam}}`

- Tüm hedefleri çalıştır:

`pio run`

- Belirtilen ortamların tüm hedeflerini çalıştır:

`pio run {{[-e|--environment]}} {{ortam1}} {{[-e|--environment]}} {{ortam2}}`

- Belirtilen hedefleri çalıştır:

`pio run {{[-t|--target]}} {{hedef1}} {{[-t|--target]}} {{hedef2}}`

- Belirli bir yapılandırma dosyasının hedeflerini çalıştır:

`pio run {{[-c|--project-conf]}} {{yol/platformio.ini}}`
