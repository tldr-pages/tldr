# podman-compose

> Запускать контейнеры и управлять ими по определению Compose Specification.
> Больше информации: <https://github.com/containers/podman-compose>.

- Вывести список всех запущенных контейнеров:

`podman-compose ps`

- Создать и запустить все контейнеры в фоновом режиме, используя локальный `docker-compose.yml`:

`podman-compose up {{[-d|--detach]}}`

- Запустить все контейнеры, собирая при необходимости:

`podman-compose up --build`

- Запустить все контейнеры, используя альтернативный файл Compose:

`podman-compose {{[-f|--file]}} {{путь/к/файлу.yaml}} up`

- Остановить все запущенные контейнеры:

`podman-compose stop`

- Удалить все контейнеры, сети и тома:

`podman-compose down {{[-v|--volumes]}}`

- Следить за логами контейнера (опустите все имена контейнеров):

`podman-compose logs {{[-f|--follow]}} {{имя_контейнера}}`

- Выполнить одноразовую команду в сервисе без проброса портов:

`podman-compose run {{имя_сервиса}} {{команда}}`
