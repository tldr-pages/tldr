# bun pm pack

> Crea un archivio `.tgz` contenente i file che verrebbero pubblicati su npm (stesso comportamento di `npm pack`).
> Maggiori informazioni: <https://bun.com/docs/pm/cli/pm#pack>.

- Crea un tarball dal workspace corrente:

`bun pm pack`

- Simula la creazione del pacchetto, eseguendo tutti i passaggi senza scrivere il tarball su disco:

`bun pm pack --dry-run`

- Salva il tarball in una directory specifica:

`bun pm pack --destination {{percorso/della/directory}}`

- Imposta un nome file esatto per il tarball:

`bun pm pack --filename {{nome_file}}`

- Salta gli script prepack, postpack e prepare:

`bun pm pack --ignore-scripts`

- Imposta il livello di compressione `gzip` (0-9, predefinito: 9):

`bun pm pack --gzip-level {{5}}`

- Mostra solo il nome file del tarball, senza log dettagliati:

`bun pm pack --quiet`
