# docker buildx history

> Работать с записями сборок сборщика.
> Больше информации: <https://docs.docker.com/reference/cli/docker/buildx/history>.

- Вывести список записей сборок для текущего сборщика:

`docker buildx history ls`

- Вывести список только неудачных сборок:

`docker buildx history ls --filter status=error`

- Показать подробности последней сборки:

`docker buildx history inspect`

- Показать подробности сборки в определённом формате:

`docker buildx history inspect {{идентификатор_сборки}} --format {{pretty|json}}`

- Вывести логи сборки перед последней:

`docker buildx history logs ^1`

- Экспортировать запись сборки в файл:

`docker buildx history export {{идентификатор_сборки}} {{[-o|--output]}} {{путь/к/файлу.dockerbuild}}`

- Удалить определённые записи сборок:

`docker buildx history rm {{идентификатор_сборки1 идентификатор_сборки2 ...}}`

- Удалить все записи сборок текущего сборщика:

`docker buildx history rm --all`
