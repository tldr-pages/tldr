# whereis

> Localiza los archivos binarios, de código fuente y de páginas de manual de un comando.
> Vea también: `which`, `whatis`, `type`.
> Más información: <https://manned.org/whereis>.

- Localiza los archivos binarios, de código fuente y de páginas de manual de SSH:

`whereis {{ssh}}`

- Localiza el [b]binario y las páginas de manual de ls:

`whereis -bm {{ls}}`

- Localiza el código fuente de gcc y las páginas de manual de Git:

`whereis -s {{gcc}} -m {{git}}`

- Localiza [b]inarios de gcc únicamente en `/usr/bin/`:

`whereis -b -B {{/usr/bin/}} -f {{gcc}}`

- Localiza binarios [i]nusuales (aquellos que tienen más o menos de un binario en el sistema):

`whereis -u *`

- Localiza binarios que tienen entradas [i]nusuales en el [m]anual (binarios que tienen más o menos de un manual instalado):

`whereis -u -m *`
