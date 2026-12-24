# docker container restart

> Reinicia uno o varios contenedores.
> Vea también: `docker container stop`, `docker container start`.
> Más información: <https://docs.docker.com/reference/cli/docker/container/restart/>.

- Reinicia un contenedor:

`docker {{[restart|container restart]}} {{contenedor}}`

- Reinicia varios contenedores:

`docker {{[restart|container restart]}} {{contenedor1 contenedor2 ...}}`

- Reinicia un contenedor, esperando un número específico de segundos antes de forzar su cierre:

`docker {{[restart|container restart]}} {{[-t|--timeout]}} {{segundos}} {{contenedor}}`

- Reinicia un contenedor enviándole una señal específica para detenerlo:

`docker {{[restart|container restart]}} {{[-s|--signal]}} {{señal}} {{contenedor}}`

- Muestra la ayuda:

`docker {{[restart|container restart]}} --help`
