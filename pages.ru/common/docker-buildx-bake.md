# docker buildx bake

> Собирать образы из Bake-файла с использованием BuildKit.
> Больше информации: <https://docs.docker.com/reference/cli/docker/buildx/bake>.

- Собрать цели по умолчанию, определённые в Bake-файле в текущем каталоге:

`docker buildx bake`

- Собрать определённые цели:

`docker buildx bake {{цель1 цель2 ...}}`

- Собрать с использованием определённого Bake-файла:

`docker buildx bake {{[-f|--file]}} {{путь/к/docker-bake.hcl}}`

- Собрать и загрузить результирующие образы в локальное хранилище образов Docker:

`docker buildx bake --load`

- Собрать и отправить результирующие образы в реестр:

`docker buildx bake --push`

- Вывести разрешённую конфигурацию сборки без сборки:

`docker buildx bake --print`

- Вывести список доступных целей или переменных:

`docker buildx bake --list {{targets|variables}}`

- Задать значение переменной:

`docker buildx bake --var {{имя}}={{значение}}`
