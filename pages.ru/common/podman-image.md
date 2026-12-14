# podman image

> Управлять образами контейнеров OCI/Docker.
> Смотрите также: `podman build`, `podman import`, `podman pull`.
> Больше информации: <https://docs.podman.io/en/latest/markdown/podman-image.1.html>.

- Вывести список локальных образов контейнеров:

`podman image {{[ls|list]}}`

- Удалить неиспользуемые локальные образы контейнеров:

`podman image prune`

- Удалить все неиспользуемые образы (не только те, у которых нет тега):

`podman image prune {{[-a|--all]}}`

- Показать историю локального образа контейнера:

`podman image history {{образ}}`
