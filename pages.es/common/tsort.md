# tsort

> Realiza una ordenación topológica.
> Un uso habitual es mostrar el orden de dependencia de los nodos en un grafo acíclico dirigido.
> Más información: <https://www.gnu.org/software/coreutils/manual/html_node/tsort-invocation.html>.

- Realiza una ordenación topológica coherente con una ordenación parcial por línea de entrada separada por espacios en blanco:

`tsort {{ruta/al/archivo}}`

- Realiza una ordenación topológica coherente con las cadenas de caracteres:

`echo -e "{{UI Backend\nBackend Database\nDocs UI}}" | tsort`
