# source

> Ejecuta comandos desde un archivo en el intérprete de comandos actual.
> Más información: <https://www.gnu.org/software/bash/manual/bash.html#index-source>.

- Evalúa el contenido de un archivo determinado:

`source {{ruta/al/archivo}}`

- Evalúa un archivo con argumentos:

`source {{ruta/al/archivo}} {{argumento1 argumento2 ...}}`

- Busca y evalúa un archivo en `$PATH`:

`source {{archivo}}`

- Busca y evalúa un archivo en un conjunto determinado de directorios:

`source -p {{ruta/al/directorio1:ruta/al/directorio2:...}} {{archivo}}`

- Evalúa el contenido de un archivo determinado (también se puede sustituir `source` por `.`):

`. {{ruta/al/archivo}}`
