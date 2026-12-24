# dockerd

> Постоянный процесс для запуска и управления контейнерами Docker.
> Больше информации: <https://docs.docker.com/reference/cli/dockerd/>.

- Запустить демон Docker:

`dockerd`

- Запустить демон Docker и настроить его на прослушивание определённых сокетов (UNIX и TCP):

`dockerd {{[-H|--host]}} unix://{{путь/к/tmp.sock}} {{[-H|--host]}} tcp://{{IP-адрес}}`

- Запустить с определённым PID-файлом демона:

`dockerd {{[-p|--pidfile]}} {{путь/к/PID-файлу}}`

- Запустить в режиме отладки:

`dockerd {{[-D|--debug]}}`

- Запустить и задать определённый уровень логирования:

`dockerd {{[-l|--log-level]}} {{debug|info|warn|error|fatal}}`
