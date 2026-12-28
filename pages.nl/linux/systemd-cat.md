# systemd-cat

> Verbind de uitvoerstromen van een pipeline of programma met het systemd-journal.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-cat.html>.

- Schrijf de uitvoer van het opgegeven commando naar het journal (beide uitvoerstromen worden vastgelegd):

`systemd-cat {{commando}}`

- Schrijf de uitvoer van een pipeline naar het journal (`stderr` blijft verbonden met de terminal):

`{{commando}} | systemd-cat`

- Gebruik de opgegeven identificatie (standaard: `cat` bij lezen uit een pipeline, anders de naam van het uitvoerbare bestand):

`{{commando}} | systemd-cat {{[-t|--identifier]}} {{id}}`

- Gebruik het opgegeven standaard prioriteitsniveau voor alle gelogde berichten:

`systemd-cat {{[-p|--priority]}} {{emerg|alert|crit|err|warning|notice|info|debug}} {{commando}}`

- Gebruik het opgegeven standaard prioriteitsniveau voor de gelogde berichten van `stderr` van het commando:

`systemd-cat --stderr-priority {{emerg|alert|crit|err|warning|notice|info|debug}} {{commando}}`
