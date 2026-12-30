# parted

> Un programa para la gestión de particiones.
> Vea también: `parted.interactive`, `cfdisk`, `partprobe`.
> Más información: <https://www.gnu.org/software/parted/manual/parted.html#Invoking-Parted>.

- Muestra las particiones de todos los dispositivos de bloques:

`sudo parted {{[-l|--list]}}`

- Crea una nueva tabla de particiones del tipo de etiqueta especificado:

`sudo parted {{/dev/sdX}} mklabel {{aix|amiga|bsd|dvh|gpt|loop|mac|msdos|pc98|sun}}`

- Crea una nueva tabla de particiones `gpt` con una partición de arranque de 500 MiB y destina el resto a la partición del sistema (`--script` omite las solicitudes de intervención del usuario):

`sudo parted {{/dev/sdX}} {{[-s|--script]}} mklabel gpt mkpart "{{nombre_partición_boot}}" 0% 500 MiB mkpart "{{nombre_partición_sistema}}" 500 MiB 100%`

- Activa la bandera de arranque de una partición:

`sudo parted {{/dev/sdX}} set {{1}} boot on`

- Inicia el modo interactivo con el disco especificado seleccionado:

`sudo parted {{/dev/sdX}}`

- Muestra la ayuda:

`parted {{[-h|--help]}}`
