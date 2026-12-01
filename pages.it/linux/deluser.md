# deluser

> Elimina un utente dal sistema.
> Maggiori informazioni: <https://manned.org/deluser>.

- Rimuovi un utente:

`sudo deluser {{nome_utente}}`

- Rimuovi un utente e la sua directory home:

`sudo deluser --remove-home {{nome_utente}}`

- Rimuovi un utente e la sua home, salvando però i suoi file in un file `.tar.gz` nella directory specificata:

`sudo deluser --backup-to {{percorso/della/directory_di_backup}} --remove-home {{nome_utente}}`

- Rimuovi un utente e tutti i file di sua proprietà:

`sudo deluser --remove-all-files {{nome_utente}}`

- Rimuovi un utente da un gruppo, senza eliminare l'utente:

`sudo deluser {{nome_utente}} {{gruppo}}`
