# soffice

> Interfaz de línea de comandos para la potente y gratuita suite LibreOffice.
> Más información: <https://help.libreoffice.org/latest/en-US/text/shared/guide/pdf_params.html>.

- Abre uno o varios archivos en modo de solo lectura:

`soffice --view {{ruta/al/archivo1 ruta/al/archivo2 ...}}`

- Muestra el contenido de uno o varios archivos:

`soffice --cat {{ruta/al/archivo1 ruta/al/archivo2 ...}}`

- Imprime archivos utilizando una impresora específica:

`soffice --pt {{nombre_de_la_impresora}} {{ruta/al/archivo1 ruta/al/archivo2 ...}}`

- Convierte todos los archivos `.doc` del directorio actual a PDF:

`soffice --convert-to pdf *.doc`
