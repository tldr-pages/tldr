# unhash

> Elimina las ubicaciones de los ejecutables incluidos en la tabla hash.
> Vea también: `hash`.
> Más información: <https://zsh.sourceforge.io/Doc/Release/Shell-Builtin-Commands.html>.

- Elimina un comando específico de la tabla hash:

`unhash {{comando}}`

- Elimina [a]lias sin sufijo:

`unhash -a {{alias}}`

- Elimina alias con [s]ufijo:

`unhash -s {{alias}}`

- Elimina [f]unciones del intérprete de comandos de la tabla hash:

`unhash -f {{función}}`

- Elimina [d]irectorios de la tabla hash:

`unhash -d {{directorio}}`

- Elimina de la tabla hash todas las funciones que coincidan con un patrón:

`unhash -f -m "{{patrón}}"`
