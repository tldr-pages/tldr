# del

> Cancella uno o più file.
> In PowerShell, questo comando è un alias di `Remove-Item`. Questa documentazione si basa sulla versione di `del` del Prompt dei comandi (`cmd`).
> Maggiori informazioni: <https://learn.microsoft.com/windows-server/administration/windows-commands/del>.

- Visualizza la documentazione del comando PowerShell equivalente:

`tldr remove-item`

- Cancella uno o più file o pattern:

`del {{pattern_di_file1 pattern_di_file2 ...}}`

- Chiedi conferma prima di cancellare ogni file:

`del {{pattern_di_file}} /p`

- Forza l'eliminazione dei file di sola lettura:

`del {{pattern_di_file}} /f`

- Elimina in modo ricorsivo i file da tutte le sottodirectory:

`del {{pattern_di_file}} /s`

- Non chiedere conferma quando si eliminano file in base a un carattere jolly globale:

`del {{pattern_di_file}} /q`

- Cancella i file in base agli attributi specificati:

`del {{pattern_di_file}} /a {{attributo}}`

- Mostra l'aiuto ed elenca gli attributi disponibili:

`del /?`
