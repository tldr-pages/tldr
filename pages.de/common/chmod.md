# chmod

> Ändere die Zugriffsberechtigungen einer Datei oder eines Verzeichnisses.
> Weitere Informationen: <https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html>.

- Gib dem Konto, dem eine Datei gehört ([u]ser), das Recht, sie auszuführen (e[x]ecute):

`chmod u+x {{pfad/zu/datei}}`

- Gib dem Konto, dem eine Datei oder ein Verzeichnis gehört ([u]ser), Rechte zum Lesen ([r]ead) und Schreiben ([w]rite):

`chmod u+rw {{pfad/zu/datei_oder_verzeichnis}}`

- Entferne die Ausführrechte (e[x]ecute) der Datei[g]ruppe und aller anderen ([o]thers):

`chmod g-x,o-x {{pfad/zu/datei}}`

- Gib [a]llen Rechte zum Lesen ([r]ead) und Ausführen (e[x]ecute):

`chmod a+rx {{pfad/zu/datei}}`

- Gib allen anderen ([o]thers, nicht in der Dateigruppe) die gleichen Rechte wie der Datei[g]ruppe:

`chmod o=g {{pfad/zu/datei}}`

- Entferne alle Rechte aller anderen ([o]thers):

`chmod o= {{pfad/zu/datei}}`

- Lege Rechte in Oktalschreibweise fest:

`chmod {{644}} {{pfad/zu/datei}}`

- Gib [a]llen rekursiv Leserechte ([r]ead) für Dateien. Gib außerdem Ausführrechte (e[X]ecute) für alle Unterverzeichnisse und für Dateien, die bereits mindestens ein Ausführrecht haben:

`chmod {{[-R|--recursive]}} a+rX {{pfad/zu/verzeichnis}}`
