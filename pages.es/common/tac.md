# tac

> Muestra y concatena archivos con las líneas en orden inverso.
> Vea también: `cat`.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/tac-invocation.html>.

- Concatena archivos específicos en orden inverso:

`tac {{ruta/al/archivo1 ruta/al/archivo2 ...}}`

- Muestra `stdin` en orden inverso:

`{{cat ruta/al/archivo}} | tac`

- Usa un separador específico:

`tac {{[-s|--separator]}} {{separador}} {{ruta/al/archivo1 ruta/al/archivo2 ...}}`

- Utiliza una `expresión regular` específica como separador:

`tac {{[-r|--regex]}} {{[-s|--separator]}} {{separador}} {{ruta/al/archivo1 ruta/al/archivo2 ...}}`

- Añade el separador antes, en lugar de después, de cada campo:

`tac {{[-b|--before]}} {{[-s|--separator]}} {{separador}} {{ruta/al/archivo1 ruta/al/archivo2 ...}}`
