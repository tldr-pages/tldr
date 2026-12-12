# zypper

> Strumento di gestione dei pacchetti di SUSE e openSUSE.
> Per i comandi equivalenti in altri gestori di pacchetti, vedi <https://wiki.archlinux.org/title/Pacman/Rosetta>.
> Maggiori informazioni: <https://en.opensuse.org/SDB:Zypper_manual>.

- Sincronizza l'elenco dei pacchetti e delle versioni disponibili:

`sudo zypper {{[ref|refresh]}}`

- Installa un nuovo pacchetto:

`sudo zypper {{[in|install]}} {{pacchetto}}`

- Rimuovi un pacchetto:

`sudo zypper {{[rm|remove]}} {{pacchetto}}`

- Aggiorna i pacchetti installati alle versioni più recenti disponibili:

`sudo zypper {{[up|update]}}`

- Cerca un pacchetto tramite parola chiave:

`zypper {{[se|search]}} {{parola_chiave}}`

- Mostra informazioni sui repository configurati:

`zypper {{[lr|repos]}} --sort-by-priority`
