# sha384sum

> Calcula sumas de comprobación criptográficas SHA384.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html>.

- Calcula la suma de comprobación SHA384 de uno o varios archivos:

`sha384sum {{ruta/al/archivo1 ruta/al/archivo2 ...}}`

- Calcula y guarda la lista de sumas de comprobación SHA384 en un archivo:

`sha384sum {{ruta/al/archivo1 ruta/al/archivo2 ...}} >{{ruta/al/archivo.sha384}}`

- Calcula una suma de comprobación SHA384 a partir de `stdin`:

`{{comando}} | sha384sum`

- Lee un archivo con sumas de comprobación SHA384 y nombres de archivo, y verifica que todos los archivos tengan sumas de comprobación coincidentes:

`sha384sum {{[-c|--check]}} {{ruta/al/archivo.sha384}}`

- Muestra un mensaje solo si faltan archivos o cuando falla la verificación:

`sha384sum {{[-c|--check]}} --quiet {{ruta/al/archivo.sha384}}`

- Muestra un mensaje únicamente cuando falle la verificación, ignorando los archivos que falten:

`sha384sum --ignore-missing {{[-c|--check]}} --quiet {{ruta/al/archivo.sha384}}`

- Comprueba una suma de comprobación SHA384 conocida de un archivo:

`echo {{suma_de_comprobación_sha384_conocida_del_archivo}} {{ruta/al/archivo}} | sha384sum {{[-c|--check]}}`
