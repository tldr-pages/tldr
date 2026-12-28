# winedbg

> De Wine-debugger, voor het debuggen van Windows- en Winelib-applicaties.
> Meer informatie: <https://manned.org/winedbg>.

- Start een programma onder de debugger:

`winedbg {{pad/naar/programma.exe}}`

- Koppel aan een al draaiend proces via zijn PID:

`winedbg {{proces_id}}`

- Debug een programma via een gdb-proxy (bestuur het vanuit gdb):

`winedbg --gdb {{pad/naar/programma.exe}}`

- Laad en inspecteer een minidump-crashbestand:

`winedbg {{pad/naar/crash.mdmp}}`

- Toon de help:

`winedbg --help`
