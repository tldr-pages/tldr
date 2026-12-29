# docker container restart

> Перезапускать один или несколько контейнеров.
> Смотрите также: `docker container stop`, `docker container start`.
> Больше информации: <https://docs.docker.com/reference/cli/docker/container/restart/>.

- Перезапустить контейнер:

`docker {{[restart|container restart]}} {{контейнер}}`

- Перезапустить несколько контейнеров:

`docker {{[restart|container restart]}} {{контейнер1 контейнер2 ...}}`

- Перезапустить контейнер, ожидая указанное количество секунд перед принудительным завершением:

`docker {{[restart|container restart]}} {{[-t|--timeout]}} {{секунды}} {{контейнер}}`

- Перезапустить контейнер, отправив определённый сигнал для его остановки:

`docker {{[restart|container restart]}} {{[-s|--signal]}} {{сигнал}} {{контейнер}}`

- Показать справку:

`docker {{[restart|container restart]}} --help`
