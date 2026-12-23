# podman network

> Создавать сети Podman и управлять ими.
> Больше информации: <https://docs.podman.io/en/latest/markdown/podman-network.1.html>.

- Вывести список всех доступных сетей:

`podman network ls`

- Создать пользовательскую сеть:

`podman network create {{имя_сети}}`

- Показать подробную информацию об одной или нескольких сетях:

`podman network inspect {{имя_сети1 имя_сети2 ...}}`

- Подключить контейнер к сети:

`podman network connect {{имя_сети}} {{имя_контейнера}}`

- Отключить контейнер от сети:

`podman network disconnect {{имя_сети}} {{имя_контейнера}}`

- Удалить все неиспользуемые сети:

`podman network prune`

- Удалить одну или несколько сетей:

`podman network rm {{имя_сети1 имя_сети2 ...}}`

- Проверить существование сети:

`podman network exists {{имя_сети}}`
