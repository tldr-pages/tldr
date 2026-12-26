# unexpand

> Convierte los espacios en tabulaciones.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/unexpand-invocation.html>.

- Convierte los espacios en cada archivo en tabulaciones y escribe el resultado en `stdout`:

`unexpand {{ruta/al/archivo}}`

- Convierte los espacios en tabulaciones, leyendo desde `stdin`:

`unexpand`

- Convierte todos los espacios, en lugar de solo los iniciales:

`unexpand {{[-a|--all]}} {{ruta/al/archivo}}`

- Convierte solo las secuencias iniciales de espacios (anula la opción -a):

`unexpand --first-only {{ruta/al/archivo}}`

- Separa las tabulaciones por un número determinado de caracteres, en lugar de 8 (activa la opción -a):

`unexpand {{[-t|--tabs]}} {{número}} {{ruta/al/archivo}}`
