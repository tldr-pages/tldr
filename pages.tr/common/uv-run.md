# uv run

> Proje ortamında bir komut veya betik çalıştırır.
> Daha fazla bilgi için: <https://docs.astral.sh/uv/reference/cli/#uv-run>.

- Bir Python betiği çalıştır:

`uv run {{path/to/script.py}}`

- Bir Python modülü çalıştır:

`uv run {{[-m|--module]}} {{module_name}}`

- Ek paketleri geçici olarak kurup bir komut çalıştır:

`uv run {{[-w|--with]}} {{package}} {{command}}`

- Bir betiği gereksinim dosyasında belirtilen paketlerle çalıştır:

`uv run --with-requirements {{path/to/requirements.txt}} {{path/to/script.py}}`

- Betiği proje bağımlılıkları olmadan yalıtılmış bir ortamda çalıştır:

`uv run --isolated {{path/to/script.py}}`

- Ortamı önceden eşitlemeden bir komut çalıştır:

`uv run --no-sync {{command}}`
