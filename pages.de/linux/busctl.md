# busctl

> Untersucht und überwacht den D-Bus.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/busctl.html>.

- Zeige alle Teilnehmer am Bus anhand ihrer Dienstnamen an:

`busctl`

- Zeige Prozessinformationen und Zugangsdaten eines Bus-Dienstes, eines Prozesses oder des Bus-Eigentümers (wenn kein Parameter angegeben ist) an:

`busctl status {{dienst|pid}}`

- Gib ausgetauschte Nachrichten aus (ohne Dienstangabe werden alle Nachrichten am Bus angezeigt):

`busctl monitor {{dienst1 dienst2 ...}}`

- Zeige einen Objektbaum für einen oder mehrere Dienste (oder alle Dienste, wenn keiner angegeben ist) an:

`busctl tree {{dienst1 dienst2 ...}}`

- Zeige Schnittstellen, Methoden, Eigenschaften und Signale des angegebenen Objekts eines Dienstes an:

`busctl introspect {{dienst}} {{pfad/zum/objekt}}`

- Rufe den aktuellen Wert einer oder mehrerer Objekteigenschaften ab:

`busctl get-property {{dienst}} {{pfad/zum/objekt}} {{schnittstellenname}} {{eigenschaftsname}}`

- Rufe eine Methode auf und zeige die Antwort an:

`busctl call {{dienst}} {{pfad/zum/objekt}} {{schnittstellenname}} {{methodenname}}`
