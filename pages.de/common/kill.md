# kill

> Sende ein Signal an einen Prozess, meist um ihn zu beenden.
> Alle Signale außer `SIGKILL` und `SIGSTOP` können vom Prozess abgefangen werden, um sich sauber zu beenden.
> Weitere Informationen: <https://manned.org/kill.1posix>.

- Beende ein Programm mit dem Standardsignal `SIGTERM` (terminate):

`kill {{prozess_id}}`

- Liste die verfügbaren Signalnamen auf (ohne das Präfix `SIG` zu verwenden):

`kill -l`

- Beende ein Programm mit dem Signal `SIGHUP` (hang up). Viele Daemons laden dabei ihre Konfiguration neu, statt sich zu beenden:

`kill {{[-1|-SIGHUP]}} {{prozess_id}}`

- Beende ein Programm mit dem Signal `SIGINT` (interrupt). Es wird üblicherweise durch Drücken von `<Ctrl c>` ausgelöst:

`kill {{[-2|-SIGINT]}} {{prozess_id}}`

- Weise das Betriebssystem an, ein Programm sofort zu beenden (das Programm kann das Signal nicht abfangen):

`kill {{[-9|-SIGKILL]}} {{prozess_id}}`

- Weise das Betriebssystem an, ein Programm anzuhalten, bis es ein `SIGCONT`-Signal ("continue") empfängt:

`kill {{[-STOP|-SIGSTOP]}} {{prozess_id}}`

- Sende das Signal `SIGUSR1` an alle Prozesse mit der angegebenen GID (Gruppen-ID):

`kill {{[-USR1|-SIGUSR1]}} -{{gruppen_id}}`
