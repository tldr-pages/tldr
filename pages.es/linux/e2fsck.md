# e2fsck

> Comprueba un sistema de archivos ext2/ext3/ext4 de Linux. La partición debe estar desmontada.
> Más información: <https://manned.org/e2fsck>.

- Comprueba el sistema de archivos e informa de cualquier bloque dañado:

`sudo e2fsck {{/dev/sdXN}}`

- Comprueba el sistema de archivos y repara automáticamente ([p]reen) cualquier bloque dañado:

`sudo e2fsck -p {{/dev/sdXN}}`

- Comprueba el sistema de archivos en modo de solo lectura:

`sudo e2fsck -c {{/dev/sdXN}}`

- [f]orza la comprobación aunque el sistema de archivos parezca estar en buen estado:

`sudo e2fsck -f {{/dev/sdXN}}`

- Realiza una prueba exhaustiva y no destructiva de lectura y escritura para detectar bloques defectuosos e incluirlos en la lista negra:

`sudo e2fsck -fccky {{/dev/sdXN}}`
