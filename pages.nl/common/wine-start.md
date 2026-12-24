# wine start

> Start een programma of open een document in een Wine-prefix.
> Een herimplementatie van het Windows-commando `start`.
> Meer informatie: <https://gitlab.winehq.org/wine/wine/-/wikis/Commands>.

- Start een Windows-programma:

`wine start {{pad\naar\programma.exe}}`

- Open een document met het bijbehorende programma:

`wine start {{pad\naar\document.ext}}`

- Start een programma vanaf een pad in Unix-stijl:

`wine start /unix {{pad/naar/programma.exe}}`

- Start een programma en wacht tot het stopt, en geef de exitcode terug:

`wine start /wait {{pad\naar\programma.exe}}`

- Start een programma geminimaliseerd of gemaximaliseerd:

`wine start {{/min|/max}} {{pad\naar\programma.exe}}`

- Start een programma vanuit een specifieke werkmap ([d]):

`wine start /d {{pad\naar\map}} {{pad\naar\programma.exe}}`

- Start een programma zonder een nieuw consolevenster te openen:

`wine start /b {{pad\naar\programma.exe}}`

- Toon de help:

`wine start /?`
