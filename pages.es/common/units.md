# units

> Convierte entre dos unidades de medida.
> Más información: <https://www.gnu.org/software/units/manual/units.html>.

- Se ejecuta en modo interactivo:

`units`

- [Interactivo] Muestra todas las unidades que contengan una cadena específica:

`search {{cadena}}`

- Muestra la conversión entre dos unidades simples:

`units {{quarts}} {{tablespoons}}`

- Convierte entre unidades con cantidades:

`units "{{15 pounds}}" {{kilograms}}`

- Muestra la conversión entre dos unidades compuestas:

`units "{{meters / second}}" "{{inches / hour}}"`

- Muestra la conversión entre unidades con dimensiones diferentes:

`units "{{acres}}" "{{ft^2}}"`

- Muestra la conversión de multiplicadores de bytes:

`units "{{15 megabytes}}" {{bytes}}`
