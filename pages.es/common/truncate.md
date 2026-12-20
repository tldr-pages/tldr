# truncate

> Reduce o amplía el tamaño de un archivo hasta el tamaño especificado.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/truncate-invocation.html>.

- Establece un tamaño de 10 GB para un archivo existente o crear un nuevo archivo con el tamaño especificado:

`truncate {{[-s|--size]}} 10G {{ruta/al/archivo}}`

- Aumenta el tamaño del archivo en 50 MiB, rellenándolo con espacios vacíos (que se leen como bytes cero):

`truncate {{[-s|--size]}} +50M {{ruta/al/archivo}}`

- Reduce el archivo en 2 GiB, eliminando datos del final del archivo:

`truncate {{[-s|--size]}} -2G {{ruta/al/archivo}}`

- Vacía el contenido del archivo:

`truncate {{[-s|--size]}} 0 {{ruta/al/archivo}}`

- Vacía el contenido del archivo, pero no crear el archivo si no existe:

`truncate {{[-s|--size]}} 0 {{[-c|--no-create]}} {{ruta/al/archivo}}`
