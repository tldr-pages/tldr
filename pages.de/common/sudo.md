# sudo

> Führe einen einzelnen Befehl als Superuser oder mit einem anderen Benutzerkonto aus.
> Siehe auch: `pkexec`, `run0`, `doas`.
> Weitere Informationen: <https://www.sudo.ws/sudo.html>.

- Führe einen Befehl als Superuser aus:

`sudo {{less /var/log/syslog}}`

- Bearbeite eine Datei als Superuser mit deinem Standardeditor:

`sudo {{[-e|--edit]}} {{/etc/fstab}}`

- Führe einen Befehl mit einem anderen Benutzerkonto und/oder einer anderen Gruppe aus:

`sudo {{[-u|--user]}} {{benutzer}} {{[-g|--group]}} {{gruppe}} {{id -a}}`

- Wiederhole den letzten Befehl mit vorangestelltem `sudo` (nur in Bash, Zsh usw.):

`sudo !!`

- Starte die Standard-Shell mit Superuser-Rechten und führe Login-Dateien (`.profile`, `.bash_profile` usw.) aus:

`sudo {{[-i|--login]}}`

- Starte die Standard-Shell mit Superuser-Rechten, ohne die Umgebung zu ändern:

`sudo {{[-s|--shell]}}`

- Starte die Standard-Shell mit dem angegebenen Benutzerkonto, lade dessen Umgebung und lies Login-Dateien (`.profile`, `.bash_profile` usw.) ein:

`sudo {{[-i|--login]}} {{[-u|--user]}} {{benutzer}}`

- Liste die erlaubten (und verbotenen) Befehle für das aufrufende Benutzerkonto in ausführlicher Form auf:

`sudo {{[-ll|--list --list]}}`
