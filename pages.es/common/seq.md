# seq

> Muestra una secuencia de números en `stdout`.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/seq-invocation.html>.

- Imprime una secuencia del 1 al 10:

`seq 10`

- Imprime una secuencia del 10 al 20:

`seq 10 20`

- Imprime cada tercer número del 5 al 20:

`seq 5 3 20`

- Imprime una secuencia inversa del 10 al 1:

`seq 10 -1 1`

- Separa la salida con un espacio en lugar de un salto de línea:

`seq {{[-s|--separator]}} " " {{5 3 20}}`

- Formatea el ancho de la salida a un mínimo de 4 dígitos, rellenando con ceros si es necesario:

`seq {{[-f|--format]}} "%04g" {{5 3 20}}`

- Imprime todos los números con el mismo ancho:

`seq {{[-w|--equal-width]}} {{5 3 20}}`
