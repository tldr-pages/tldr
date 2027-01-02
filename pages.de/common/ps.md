# ps

> Zeige Informationen über laufende Prozesse an.
> Weitere Informationen: <https://manned.org/ps>.

- Liste alle laufenden Prozesse auf:

`ps aux`

- Liste alle laufenden Prozesse mit vollständiger Befehlszeile auf:

`ps auxww`

- Suche nach einem Prozess, der eine bestimmte Zeichenkette enthält (die eckigen Klammern verhindern, dass `grep` sich selbst findet):

`ps aux | grep {{[z]eichenkette}}`

- Liste alle Prozesse des aktuellen Benutzerkontos in besonders ausführlichem Format auf:

`ps {{[-u|--user]}} $(id {{[-u|--user]}}) -F`

- Liste alle Prozesse des aktuellen Benutzerkontos als Baum auf:

`ps {{[-u|--user]}} $(id {{[-u|--user]}}) f`

- Ermittle die PID des übergeordneten Prozesses:

`ps {{[-o|--format]}} ppid= {{[-p|--pid]}} {{prozess_id}}`

- Sortiere Prozesse nach Speicherverbrauch:

`ps {{[k|--sort]}} size`

- Zeige die Threads eines bestimmten Prozesses an:

`ps -L {{[-p|--pid]}} {{prozess_id}}`
