# cmd

> L'interprete dei comandi di Windows.
> Maggiori informazioni: <https://learn.microsoft.com/windows-server/administration/windows-commands/cmd>.

- Avvia una sessione di shell interattiva:

`cmd`

- Esegui [c]omandi specifici:

`cmd /c {{echo cmd è eseguito}}`

- Esegui uno script specifico:

`cmd {{percorso\dello\script.bat}}`

- Esegui comandi specifici e poi apri una shell interattiva:

`cmd /k {{echo cmd è eseguito}}`

- Avvia una sessione di shell interattiva con `echo` disabilitato nell'output dei comandi:

`cmd /q`

- Avvia una sessione di shell interattiva con l'espansione ritardata delle [v]ariabili abilitata o disabilitata:

`cmd /v:{{on|off}}`

- Avvia una sessione di shell interattiva con le [e]stensioni dei comandi abilitate o disabilitate:

`cmd /e:{{on|off}}`

- Avvia una sessione di shell interattiva usando la codifica [u]nicode:

`cmd /u`
