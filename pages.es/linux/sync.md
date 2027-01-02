# sync

> Vacía todas las operaciones de escritura pendientes en los discos correspondientes.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/sync-invocation.html>.

- Vacía todas las operaciones de escritura pendientes en todos los discos:

`sync`

- Vacía todas las operaciones de escritura pendientes de un único archivo al disco:

`sync {{ruta/al/archivo}}`

- Vacía las escrituras y elimina las cachés del sistema de archivos:

`sync; echo 3 | sudo tee /proc/sys/vm/drop_caches`
