# podman load

> Загружать образ из oci-archive или docker-archive, созданного с помощью `podman save`.
> Смотрите также: `podman save`, `podman import`.
> Больше информации: <https://docs.podman.io/en/latest/markdown/podman-load.1.html>.

- Загрузить образ из файла `.tar`:

`podman load {{[-i|--input]}} {{путь/к/файлу.tar}}`

- Загрузить образ из сжатого файла `.tar`:

`podman load {{[-i|--input]}} {{путь/к/файлу.tar.ext}}`

- Загрузить образ и показать тихий вывод (только идентификатор образа):

`podman load {{[-q|--quiet]}} {{[-i|--input]}} {{путь/к/файлу.tar}}`

- Загрузить образ из `stdin`:

`podman <{{путь/к/файлу.tar}} load`
