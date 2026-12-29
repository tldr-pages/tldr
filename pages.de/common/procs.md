# procs

> Zeigt Informationen über aktive Prozesse an.
> Weitere Informationen: <https://github.com/dalance/procs/blob/master/man/procs.1.adoc>.

- Liste alle Prozesse mit PID, Benutzer, CPU-Auslastung, Speicherverbrauch und startendem Befehl auf:

`procs`

- Liste alle Prozesse als Baumansicht auf:

`procs --tree`

- Liste Prozesse auf, deren startender Befehl `zsh` enthält:

`procs zsh`

- Liste alle Prozesse aufsteigend oder absteigend nach CPU-Zeit sortiert auf:

`procs {{--sorta|--sortd}} cpu`

- Liste Prozesse auf, deren PID, Befehl oder Benutzer `41` oder `firefox` enthält:

`procs --or {{PID|command|user}} 41 firefox`

- Liste Prozesse auf, die sowohl die PID `41` als auch einen Befehl oder Benutzer mit `zsh` haben:

`procs --and 41 zsh`
