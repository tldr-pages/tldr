# podman save

> Сохранять образ в локальный файл или каталог.
> Смотрите также: `podman load`, `podman export`.
> Больше информации: <https://docs.podman.io/en/latest/markdown/podman-save.1.html>.

- Сохранить образ в файл `.tar`:

`podman save {{[-o|--output]}} {{путь/к/файлу.tar}} {{образ:тег}}`

- Сохранить образ в `stdout`:

`podman save {{образ:тег}} >{{путь/к/файлу.tar}}`

- Сохранить образ со сжатием:

`podman save {{образ:тег}} | {{gzip|bzip2|xz|zstd|zstdchunked}} >{{путь/к/файлу.tar.ext}}`

- Перенести образ на удалённую систему со сжатием на лету и индикатором прогресса:

`podman save {{образ:тег}} | zstd {{[-T|--threads]}} 0 --ultra | pv | ssh {{пользователь}}@{{удалённый_хост}} podman load`
