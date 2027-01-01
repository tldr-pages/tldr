# distrobox create

> Crea un contenedor Distrobox.
> El contenedor creado estará estrechamente integrado con el sistema anfitrión, lo que permitirá compartir el directorio `$HOME` del usuario, el almacenamiento externo, los dispositivos USB externos, las aplicaciones gráficas (X11/Wayland) y el audio.
> Vea también: `distrobox`.
> Más información: <https://distrobox.it/usage/distrobox-create/>.

- Crea un contenedor Distrobox utilizando la imagen de Ubuntu:

`distrobox create {{nombre_del_contenedor}} {{[-i|--image]}} {{ubuntu:latest}}`

- Clona un contenedor de Distrobox:

`distrobox create {{[-c|--clone]}} {{nombre_del_contenedor}} {{nombre_del_contenedor_clonado}}`
