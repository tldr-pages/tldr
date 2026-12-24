# bun pm

> Un insieme di strumenti per lavorare con il gestore di pacchetti di Bun.
> Alcuni sottocomandi come `pack`, `pkg`, ecc. hanno la propria documentazione.
> Maggiori informazioni: <https://bun.com/docs/pm/cli/pm>.

- Crea un tarball del workspace corrente:

`bun pm pack`

- Stampa il percorso della directory `bin`:

`bun pm bin`

- Mostra le dipendenze attendibili predefinite:

`bun pm default-trusted`

- Stampa il nome utente del registro npm:

`bun pm whoami`

- Genera e stampa l'hash del lockfile corrente:

`bun pm hash`

- Elenca le dipendenze non attendibili correnti che contengono script:

`bun pm untrusted`

- Migra il lockfile di un altro gestore di pacchetti senza installare nulla:

`bun pm migrate`

- Ottieni una proprietà da `package.json`:

`bun pm pkg get {{proprietà}}`
