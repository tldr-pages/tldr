# ipconfig

> Mostra e gestisci la configurazione di rete di Windows.
> Maggiori informazioni: <https://learn.microsoft.com/windows-server/administration/windows-commands/ipconfig>.

- Elenca tutte le schede di rete:

`ipconfig`

- Mostra un elenco dettagliato delle schede di rete:

`ipconfig /all`

- Rinnova gli indirizzi IP di una scheda di rete:

`ipconfig /renew {{scheda_di_rete}}`

- Libera gli indirizzi IP di una scheda di rete:

`ipconfig /release {{scheda_di_rete}}`

- Mostra la cache DNS locale:

`ipconfig /displaydns`

- Rimuovi tutti i dati dalla cache DNS locale:

`ipconfig /flushdns`
