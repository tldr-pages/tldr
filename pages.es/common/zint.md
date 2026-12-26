# zint

> Genera códigos de barras y códigos QR.
> Más información: <https://zint.org.uk/manual/chapter/4/>.

- Genera un código de barras y lo guarda:

`zint --data "{{datos_UTF-8}}" --output {{ruta/al/archivo}}`

- Especifica un tipo de código y lo genera:

`zint --barcode {{tipo_de_código}} --data "{{datos_UTF-8}}" --output {{ruta/al/archivo}}`

- Enumera todos los tipos de códigos de barras soportados:

`zint --types`
