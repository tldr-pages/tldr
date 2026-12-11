# bun test

> Esegui i test usando il test runner integrato di Bun.
> È un test runner veloce e compatibile con Jest che cerca i file `*.test.ts` (e simili).
> Maggiori informazioni: <https://bun.com/docs/test>.

- Esegui tutti i file di test trovati nel progetto:

`bun test`

- Esegui uno specifico file o directory di test:

`bun test {{percorso/del/file.test.ts}}`

- Esegui i test in modalità "watch" (li riesegue automaticamente quando i file cambiano):

`bun test --watch`

- Esegui i test e genera un report di copertura del codice:

`bun test --coverage`
