# sum

> Calcula las sumas de comprobación y el número de bloques de un archivo.
> Es un antecesor del más moderno `cksum`.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/sum-invocation.html>.

- Calcula una suma de comprobación con un algoritmo compatible con BSD y bloques de 1024 bytes:

`sum {{ruta/al/archivo}}`

- Calcula una suma de comprobación con un algoritmo compatible con System V y bloques de 512 bytes:

`sum {{[-s|--sysv]}} {{ruta/al/archivo}}`
