# cat

> Stampa e concatena file.
> Vedi anche: `bat`.
> Maggiori informazioni: <https://www.gnu.org/software/coreutils/manual/html_node/cat-invocation.html>.

- Stampa il contenuto di un file su `stdout`:

`cat {{percorso/del/file}}`

- Concatena diversi file in un file di output:

`cat {{percorso/del/file1 percorso/del/file2 ...}} >{{percorso/del/file_di_output}}`

- Aggiungi diversi file in coda a un file di output:

`cat {{percorso/del/file1 percorso/del/file2 ...}} >>{{percorso/del/file_di_output}}`

- Scrivi in un file in modo interattivo:

`cat >{{percorso/del/file}}`

- Numera tutte le righe di output:

`cat {{[-n|--number]}} {{percorso/del/file}}`

- Mostra tutti i caratteri, inclusi tabulazioni, terminazioni di riga e caratteri non stampabili:

`cat {{[-A|--show-all]}} {{percorso/del/file}}`

- Ometti le righe vuote ripetute:

`cat {{[-s|--squeeze-blank]}} {{percorso/del/file}}`

- Passa il contenuto di un file a un altro programma tramite `stdin`:

`cat {{percorso/del/file}} | {{programma}}`
