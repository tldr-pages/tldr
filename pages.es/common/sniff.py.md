# sniff.py

> Captura y muestra paquetes de red utilizando la biblioteca `pcapy`.
> Forma parte del paquete Impacket.
> Más información: <https://github.com/fortra/impacket>.

- Muestra las interfaces de red disponibles y selecciona una para empezar a capturar paquetes (requiere `sudo`):

`sudo sniff.py`

- Captura paquetes y guarda el resultado en un archivo mientras se muestra en la terminal:

`sudo sniff.py | sudo tee {{ruta/al/archivo_de_salida}}`
