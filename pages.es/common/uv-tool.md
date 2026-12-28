# uv tool

> Instala y ejecuta comandos proporcionados por paquetes de Python.
> Más información: <https://docs.astral.sh/uv/reference/cli/#uv-tool>.

- Ejecuta un comando de un paquete sin instalarlo:

`uv tool run {{comando}}`

- Instala un paquete de Python en todo el sistema:

`uv tool install {{paquete}}`

- Instala desde un repositorio Git específico con una etiqueta concreta:

`uv tool install "git+{{repositorio_url}}@{{v1.2.3}}"`

- Actualiza un paquete de Python instalado:

`uv tool upgrade {{paquete}}`

- Desinstala un paquete de Python:

`uv tool uninstall {{paquete}}`

- Muestra una lista de los paquetes de Python instalados en todo el sistema:

`uv tool list`
