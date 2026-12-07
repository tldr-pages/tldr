# cfdisk

> Gestiona las tablas de particiones y las particiones de un disco duro mediante una interfaz gráfica de usuario basada en curses.
> Vea también: `parted`.
> Más información: <https://manned.org/cfdisk>.

- Inicia el gestor de particiones con un dispositivo específico:

`sudo cfdisk {{/dev/sdX}}`

- Crea una nueva tabla de particiones para un dispositivo específico y gestionarla:

`sudo cfdisk {{[-z|--zero]}} {{/dev/sdX}}`
