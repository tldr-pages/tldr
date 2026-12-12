# toe

> Enumera los tipos de terminal y sus descripciones de la base de datos terminfo.
> Vea también: `infocmp`, `tic`.
> Más información: <https://manned.org/toe>.

- Enumera las entradas del primer directorio de la base de datos de terminales encontradas (normalmente en `/usr/share/terminfo`):

`toe`

- Enumera las entradas de todos los directorios de la base de datos de terminales:

`toe -a`

- Ordena las entradas por nombre e identifica la base de datos de terminales a la que pertenecen:

`toe -a -s`

- Enumera las entradas de un directorio específico:

`toe {{ruta/al/directorio_terminfo}}`

- Muestra cada directorio de la base de datos de terminales a medida que se accede a él:

`toe -h`

- Muestra la versión:

`toe -V`
