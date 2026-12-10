# sha512sum

> Calcula sumas de comprobación criptográficas SHA512.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/sha2-utilities.html>.

- Calcula la suma de comprobación SHA512 de uno o varios archivos:

`sha512sum {{ruta/al/archivo1 ruta/al/archivo2 ...}}`

- Calcula y guarda la lista de sumas de comprobación SHA512 en un archivo:

`sha512sum {{ruta/al/archivo1 ruta/al/archivo2 ...}} >{{ruta/al/archivo.sha512}}`

- Calcula una suma de comprobación SHA512 a partir de `stdin`:

`{{comando}} | sha512sum`

- Lee un archivo con sumas de comprobación SHA512 y sus nombres de archivo, y verifica que todos los archivos tengan sumas de comprobación coincidentes:

`sha512sum {{[-c|--check]}} {{ruta/al/archivo.sha512}}`

- Muestra un mensaje únicamente si faltan archivos o cuando falla la verificación:

`sha512sum {{[-c|--check]}} --quiet {{ruta/al/archivo.sha512}}`

- Muestra un mensaje únicamente cuando falle la verificación, ignorando los archivos que falten:

`sha512sum --ignore-missing {{[-c|--check]}} --quiet {{ruta/al/archivo.sha512}}`

- Comprueba una suma de comprobación SHA512 conocida de un archivo:

`echo {{suma_de_comprobación_sha512_conocida_del_archivo}} {{ruta/al/archivo}} | sha512sum {{[-c|--check]}}`
