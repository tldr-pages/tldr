# podman rmi

> Удалять образы OCI/Docker.
> Больше информации: <https://docs.podman.io/en/latest/markdown/podman-rmi.1.html>.

- Удалить один или несколько образов по имени:

`podman rmi {{образ1:тег образ2:тег ...}}`

- Принудительно удалить образ:

`podman rmi {{[-f|--force]}} {{образ}}`

- Удалить образ без удаления родительских образов без тегов:

`podman rmi --no-prune {{образ}}`

- Показать справку:

`podman rmi {{[-h|--help]}}`
