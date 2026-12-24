# gxl2dot

> Convert a graph from `gxl` to `dot` format.
> See also: `dot2gxl`.
> More information: <https://graphviz.org/pdf/gxl2gv.1.pdf>.

- Convert a graph from `gxl` to `dot` format:

`gxl2dot -o {{output.dot}} {{input.gxl}}`

- Convert a graph using `stdin` and `stdout`:

`gxl2dot <{{input.gxl}} >{{output.dot}}`

- Force the input to be treated as GXL and generate DOT output:

`gxl2dot -d -o {{output.dot}} {{input_file}}`

- Display help:

`gxl2dot -?`
