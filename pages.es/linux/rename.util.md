# rename

> Renombra varios archivos.
> ADVERTENCIA: Este comando sobrescribirá los archivos sin pedir confirmación, a menos que se utilice la opción `--no-act`.
> Nota: Esta página hace referencia al comando del paquete `util-linux`.
> Más información: <https://manned.org/rename>.

- Renombra archivos mediante sustituciones simples (sustituye una cadena por otra dondequiera que aparezca):

`rename {{cadena}} {{sustitución}} {{*}}`

- Simula la ejecución del programa sin realizar ninguna acción:

`rename {{[-vn|--verbose --no-act]}} {{cadena}} {{sustitución}} {{*}}`

- No sobrescribe archivos existentes:

`rename {{[-o|--no-overwrite]}} {{cadena}} {{sustitución}} {{*}}`

- Cambia las extensiones de los archivos:

`rename {{.ext}} {{.bak}} {{*.ext}}`

- Añade un prefijo a todos los nombres de archivo del directorio actual:

`rename '' '{{prefijo}}' {{*}}`

- Renombra un grupo de archivos numerados de forma ascendente, rellenando con ceros los números hasta 3 dígitos:

`rename {{prefijo}} {{prefijo00}} {{prefijo?}} && rename {{prefijo}} {{prefijo0}} {{prefijo??}}`
