# bun publish

> Pubblica un pacchetto sul registro npm.
> Maggiori informazioni: <https://bun.com/docs/pm/cli/publish>.

- Pubblica il pacchetto corrente sul registro npm:

`bun publish`

- Pubblica un pacchetto da una directory specifica:

`bun publish {{percorso/della/directory_del_pacchetto}}`

- Pubblica un pacchetto con scope con uno specifico livello di accesso:

`bun publish --access {{public|restricted}}`

- Pubblica un pacchetto su un registro personalizzato:

`bun publish --registry {{registro}}`

- Simula cosa verrebbe pubblicato senza caricare nulla:

`bun publish --dry-run`

- Pubblica un pacchetto con uno specifico tag di distribuzione:

`bun publish --tag {{nome_tag}}`

- Pubblica con una password monouso per gli account con 2FA abilitata:

`bun publish --otp {{password_monouso}}`

- Pubblica usando uno specifico tipo di autenticazione:

`bun publish --auth-type {{web|legacy}}`
