# capa

> Identify capabilities in executable files by matching features against rules.
> More information: <https://github.com/mandiant/capa/blob/master/doc/usage.md>.

- Identify capabilities in a binary:

`capa {{path/to/binary}}`

- Analyze a file using a specific input format:

`capa {{[-f|--format]}} {{sc32|sc64|pe|...}} {{path/to/file}}`

- Report all feature match details, including addresses:

`capa {{[-vv|--vverbose]}} {{path/to/binary}}`

- Emit results as JSON:

`capa {{[-j|--json]}} {{path/to/binary}} > {{path/to/output.json}}`

- Filter rules by meta field values, such as a rule name or namespace:

`capa {{[-t|--tag]}} "{{tag}}" {{path/to/binary}}`

- Use custom rules instead of the embedded rule set:

`capa {{[-r|--rules]}} {{path/to/rules}} {{path/to/binary}}`
