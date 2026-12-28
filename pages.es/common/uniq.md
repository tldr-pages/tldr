# uniq

> Muestra las líneas únicas de una entrada o un archivo.
> Dado que no detecta líneas repetidas a menos que estén contiguas, primero hay que ordenarlas.
> Vea también: `sort`.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/uniq-invocation.html>.

- Muestra cada línea una sola vez:

`sort {{ruta/al/archivo}} | uniq`

- Muestra solo las líneas únicas:

`sort {{ruta/al/archivo}} | uniq {{[-u|--unique]}}`

- Muestra solo las líneas duplicadas:

`sort {{ruta/al/archivo}} | uniq {{[-d|--repeated]}}`

- Muestra cada línea una sola vez sin distinguir entre mayúsculas y minúsculas:

`sort {{ruta/al/archivo}} | uniq {{[-i|--ignore-case]}}`

- Mostrar el número de veces que aparece cada línea junto con dicha línea:

`sort {{ruta/al/archivo}} | uniq {{[-c|--count]}}`

- Muestra el número de veces que aparece cada línea, ordenadas por frecuencia:

`sort {{ruta/al/archivo}} | uniq {{[-c|--count]}} | sort {{[-nr|--numeric-sort --reverse]}}`

- Compara solo los primeros 10 caracteres de cada línea para determinar si son únicos:

`sort {{ruta/al/archivo}} | uniq {{[-w|--check-chars]}} 10`

- Compara el texto a partir de los primeros 5 caracteres de cada línea para determinar si son únicos:

`sort {{ruta/al/archivo}} | uniq {{[-s|--skip-chars]}} 5`
