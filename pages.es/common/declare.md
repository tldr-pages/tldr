# declare

> Declara variables y les da atributos.
> Vea también: `alias`.
> Más información: <https://www.gnu.org/software/bash/manual/bash.html#index-declare>.

- Declara una variable de cadena con el valor especificado:

`declare {{variable}}="{{valor}}"`

- Declara una variable de tipo entero con el valor especificado:

`declare -i {{variable}}="{{valor}}"`

- Declara una variable de tipo matriz con el valor especificado:

`declare -a {{variable}}=({{item_a item_b item_c}})`

- Declara una variable de tipo matriz asociativa con el valor especificado:

`declare -A {{variable}}=({{[key_a]=item_a [key_b]=item_b [key_c]=item_c}})`

- Declara una variable de cadena de lectura sola con el valor especificado:

`declare -r {{variable}}="{{valor}}"`

- Declara una variable global dentro de una función con el valor especificado:

`declare -g {{variable}}="{{valor}}"`

- Muestra la definición de una función:

`declare -f {{nombre_función}}`

- Muestra la definición de una variable:

`declare -p {{nombre_variable}}`
