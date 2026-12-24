# bun pm pkg

> Gestisci i dati di `package.json` con le operazioni `get`, `set`, `delete` e `fix`.
> Maggiori informazioni: <https://bun.com/docs/pm/cli/pm#pkg>.

- Ottieni tutte le proprietà da `package.json`:

`bun pm pkg get`

- Ottieni una singola proprietà:

`bun pm pkg get {{proprietà}}`

- Ottieni più proprietà:

`bun pm pkg get {{proprietà1 proprietà2 proprietà3 ...}}`

- Ottieni una proprietà annidata:

`bun pm pkg get {{proprietà}}.{{attributo}}`

- Imposta una proprietà:

`bun pm pkg set {{proprietà}}="{{valore}}"`

- Elimina una proprietà:

`bun pm pkg delete {{proprietà}}`

- Correggi automaticamente i problemi comuni in `package.json`:

`bun pm pkg fix`
