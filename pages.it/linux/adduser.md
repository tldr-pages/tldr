# adduser

> Strumento per aggiungere utenti.
> Maggiori informazioni: <https://manned.org/adduser>.

- Crea un nuovo utente con una directory home predefinita e chiedi all'utente di impostare una password:

`adduser {{nome_utente}}`

- Crea un nuovo utente senza una directory home:

`adduser --no-create-home {{nome_utente}}`

- Crea un nuovo utente con una directory home nel percorso specificato:

`adduser --home {{percorso/della/home}} {{nome_utente}}`

- Crea un nuovo utente con la shell specificata come shell di accesso:

`adduser --shell {{percorso/della/shell}} {{nome_utente}}`

- Crea un nuovo utente appartenente al gruppo specificato:

`adduser --ingroup {{gruppo}} {{nome_utente}}`
