# systemd-run

> Voer programma's uit in tijdelijke scope-eenheden, service-eenheden of door pad, socket of timer getriggerde service-eenheden.
> Meer informatie: <https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html>.

- Start een tijdelijke service:

`sudo systemd-run {{commando}} {{argument1 argument2 ...}}`

- Start een tijdelijke service onder de servicemanager van de huidige gebruiker (zonder rechten):

`systemd-run --user {{commando}} {{argument1 argument2 ...}}`

- Start een tijdelijke service met een eigen eenheidsnaam en beschrijving:

`sudo systemd-run {{[-u|--unit]}} {{naam}} --description {{tekenreeks}} {{commando}} {{argument1 argument2 ...}}`

- Start een tijdelijke service met een eigen omgevingsvariabele die niet wordt opgeruimd nadat deze stopt:

`sudo systemd-run {{[-r|--remain-after-exit]}} {{[-E|--setenv]}} {{naam}}={{waarde}} {{commando}} {{argument1 argument2 ...}}`

- Start een tijdelijke timer die periodiek zijn tijdelijke service uitvoert (zie `man systemd.time` voor het formaat van kalendergebeurtenissen):

`sudo systemd-run --on-calendar={{kalendergebeurtenis}} {{commando}} {{argument1 argument2 ...}}`

- Deel de terminal met het programma (voor interactieve invoer/uitvoer) en zorg dat de uitvoeringsdetails blijven bestaan nadat het programma stopt:

`systemd-run {{[-r|--remain-after-exit]}} --pty {{commando}}`

- Stel eigenschappen (bijv. CPUQuota, MemoryMax) van het proces in en wacht tot het stopt:

`systemd-run {{[-p|--property]}} MemoryMax={{geheugen_in_bytes}} {{[-p|--property]}} CPUQuota={{percentage_cpu_tijd}}% --wait {{commando}}`

- Gebruik het programma in een shell-pipeline:

`{{commando1}} | systemd-run {{[-P|--pipe]}} {{commando2}} | {{commando3}}`
