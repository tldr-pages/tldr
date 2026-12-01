# lsusb

> Mostra informazioni sui bus USB e sui dispositivi collegati.
> Maggiori informazioni: <https://manned.org/lsusb>.

- Elenca tutti i dispositivi USB disponibili:

`lsusb`

- Mostra la gerarchia USB come un albero:

`lsusb {{[-t|--tree]}}`

- Elenca informazioni dettagliate sui dispositivi USB:

`sudo lsusb {{[-v|--verbose]}}`

- Elenca informazioni dettagliate su un dispositivo USB:

`sudo lsusb {{[-v|--verbose]}} -s {{bus}}:{{numero_dispositivo}}`

- Elenca solo i dispositivi con un determinato ID fornitore e ID prodotto:

`lsusb -d {{fornitore}}:{{prodotto}}`
