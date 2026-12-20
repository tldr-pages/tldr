# viddy

> Run a command periodically and browse its output history.
> More information: <https://github.com/sachaos/viddy>.

- Run a command periodically:

`viddy {{command}}`

- Run a command every 5 seconds:

`viddy --interval 5s {{command}}`

- Highlight changes between updates:

`viddy --differences {{command}}`

- Highlight deleted lines between updates:

`viddy --deletion-differences {{command}}`

- Hide the header:

`viddy --no-title {{command}}`

- Disable line wrapping:

`viddy --unfold {{command}}`

- Display help:

`viddy --help`

- Display version:

`viddy --version`
