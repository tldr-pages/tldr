# navi

> Una herramienta interactiva de hojas de referencia para la línea de comandos y los lanzadores de aplicaciones.
> Vea también: `tldr`, `cheatshh`, `cheat`.
> Más información: <https://github.com/denisidoro/navi>.

- Navega por todas las hojas de referencia disponibles:

`navi`

- Explora la hoja de referencia de `navi` en sí:

`navi fn welcome`

- Muestra un comando de la hoja de referencia sin ejecutarlo:

`navi --print`

- Muestra el código fuente del widget del intérprete de comandos (detecta automáticamente tu intérprete de comandos si es posible, pero también se puede especificar manualmente):

`navi widget {{intérprete_de_comandos}}`

- Selecciona automáticamente y ejecuta el fragmento de código que mejor se ajuste a una consulta:

`navi {{[-q|--query]}} '{{consulta}}' --best-match`
