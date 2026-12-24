# git am

> Applica file di patch e crea un commit. Utile quando si ricevono commit via email.
> Vedi anche: `git format-patch`.
> Maggiori informazioni: <https://git-scm.com/docs/git-am>.

- Applica e committa le modifiche di un file di patch locale:

`git am {{percorso/del/file.patch}}`

- Applica e committa le modifiche di un file di patch remoto:

`curl {{[-L|--location]}} {{https://example.com/file.patch}} | git am`

- Interrompi l'applicazione di un file di patch:

`git am --abort`

- Applica quanto possibile di un file di patch, salvando le parti non applicabili in file `.rej`:

`git am --reject {{percorso/del/file.patch}}`
