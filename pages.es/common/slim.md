# slim

> Analiza y optimiza imágenes de Docker.
> Más información: <https://github.com/slimtoolkit/slim#usage-details>.

- Inicia Slim en modo interactivo:

`slim`

- Analiza capas de Docker de una imagen determinada:

`slim xray --target {{imagen:etiqueta}}`

- Comprobar la validación de un Dockerfile:

`slim lint --target {{ruta/a/Dockerfile}}`

- Analiza y genera una imagen de Docker optimizada:

`slim build {{imagen:etiqueta}}`

- Muestra la ayuda de un subcomando:

`slim {{subcomando}} --help`
