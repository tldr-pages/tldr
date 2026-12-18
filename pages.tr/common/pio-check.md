# pio check

> Bir PlatformIO projesinde statik analiz kontrolü gerçekleştir.
> Daha fazla bilgi için: <https://docs.platformio.org/en/latest/core/userguide/cmd_check.html>.

- Mevcut proje üzerinde temel bir analiz kontrolü gerçekleştir:

`pio check`

- Belirli bir proje üzerinde temel bir analiz kontrolü gerçekleştir:

`pio check {{[-d|--project-dir]}} {{yol/proje_dizini}}`

- Belirli bir ortam için analiz kontrolü gerçekleştir:

`pio check {{[-e|--environment]}} {{ortam}}`

- Bir analiz kontrolü gerçekleştir ve yalnızca belirtilen hata önem derecesi türünü raporla:

`pio check --severity {{low|medium|high}}`

- Bir analiz kontrolü gerçekleştir ve ortamları işlerken ayrıntılı bilgi göster:

`pio check {{[-v|--verbose]}}`
