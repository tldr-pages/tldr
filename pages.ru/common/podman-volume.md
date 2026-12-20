# podman volume

> Управлять томами Podman.
> Больше информации: <https://docs.podman.io/en/latest/markdown/podman-volume.1.html>.

- Вывести список локальных томов:

`podman volume ls`

- Создать именованный том:

`podman volume create {{имя_тома}}`

- Экспортировать содержимое тома в файл `.tar`:

`podman volume export {{[-o|--output]}} {{путь/к/файлу.tar}} {{имя_тома}}`

- Импортировать содержимое tar-архива в существующий том Podman:

`podman volume import {{имя_тома}} {{путь/к/файлу.tar}}`

- Удалить все неиспользуемые тома:

`podman volume prune {{[-a|--all]}}`
