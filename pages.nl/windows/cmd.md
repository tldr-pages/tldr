# cmd

> De Windows-opdrachtinterpreter.
> Meer informatie: <https://learn.microsoft.com/windows-server/administration/windows-commands/cmd>.

- Start een interactieve shellsessie:

`cmd`

- Voer specifieke [c]ommando's uit:

`cmd /c {{echo cmd wordt uitgevoerd}}`

- Voer een specifiek script uit:

`cmd {{pad\naar\script.bat}}`

- Voer specifieke commando's uit en start vervolgens een interactieve shell:

`cmd /k {{echo cmd wordt uitgevoerd}}`

- Start een interactieve shellsessie waarbij `echo` is uitgeschakeld in de opdrachtuitvoer:

`cmd /q`

- Start een interactieve shellsessie met vertraagde [v]ariabele-expansie in- of uitgeschakeld:

`cmd /v:{{on|off}}`

- Start een interactieve shellsessie met opdracht[e]xtensies in- of uitgeschakeld:

`cmd /e:{{on|off}}`

- Start een interactieve shellsessie met gebruikte [u]nicode-codering:

`cmd /u`
