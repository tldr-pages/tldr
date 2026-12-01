# fail2ban-client

> Configura e controlla il server fail2ban.
> Maggiori informazioni: <https://manned.org/fail2ban-client>.

- Mostra lo stato generale del server fail2ban ed elenca le jail attive:

`fail2ban-client status`

- Mostra lo stato di una specifica jail:

`fail2ban-client status {{jail}}`

- Rimuovi uno specifico IP dalla lista dei ban di una jail:

`fail2ban-client set {{jail}} unbanip {{indirizzo_ip}}`

- Verifica che il server fail2ban sia in esecuzione:

`fail2ban-client ping`
