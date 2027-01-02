# tree-sitter parse

> Parse source files using a tree-sitter grammar.
> More information: <https://tree-sitter.github.io/tree-sitter/cli/parse.html>.

- Parse one or more source files:

`tree-sitter {{[p|parse]}} {{path/to/file1 path/to/file2 ...}}`

- Parse a file using a specific grammar directory (implies `--rebuild`):

`tree-sitter {{[p|parse]}} {{[-p|--grammar-path]}} {{path/to/grammar}} {{path/to/file}}`

- Output the parse tree in a pretty-printed CST or XML format:

`tree-sitter {{[p|parse]}} {{[-c|--cst|-x|--xml]}} {{path/to/file}}`

- Output parsing results in JSON format:

`tree-sitter {{[p|parse]}} {{[-j|--json-summary]}} {{path/to/file}}`

- Show parsing statistics and measure execution time while suppressing main output:

`tree-sitter {{[p|parse]}} {{[-q|--quiet]}} {{[-s|--stat]}} {{[-t|--time]}} {{path/to/file}}`

- Display a parsing debug log:

`tree-sitter {{[p|parse]}} {{[-d|--debug]}} {{quiet|normal|pretty}} {{path/to/file}}`

- Generate `log.html` with debug graphs and open it in the default browser:

`tree-sitter {{[p|parse]}} {{[-D|--debug-graph]}} --open-log {{path/to/file}}`

- Abort parsing if it exceeds a timeout in microseconds:

`tree-sitter {{[p|parse]}} --timeout {{microseconds}} {{path/to/file}}`
