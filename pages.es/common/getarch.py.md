# getArch.py

> Determina la arquitectura del sistema operativo (x86 o x64) de un sistema Windows remoto.
> Forma parte del conjunto de herramientas Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Comprueba la arquitectura de un único sistema de destino:

`getArch.py -target {{destino}}`

- Comprueba la arquitectura de varios objetivos a partir de un archivo (uno por línea):

`getArch.py -targets {{ruta/al/archivo_de_objetivos}}`

- Establece un tiempo de espera personalizado para el socket (el valor predeterminado es de 2 segundos):

`getArch.py -target {{destino}} -timeout {{segundos}}`

- Activa el modo de depuración para obtener una salida detallada:

`getArch.py -target {{destino}} -debug`
