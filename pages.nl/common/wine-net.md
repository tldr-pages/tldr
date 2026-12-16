# wine net

> Start, stop en toon Windows-services in een Wine-prefix.
> Een herimplementatie van een deel van het Windows-commando `net`.
> Meer informatie: <https://gitlab.winehq.org/wine/wine/-/wikis/Commands>.

- Toon de momenteel draaiende services:

`wine net start`

- Start een specifieke service:

`wine net start {{servicenaam}}`

- Stop een draaiende service:

`wine net stop {{servicenaam}}`

- Toon de huidige netwerkverbindingen:

`wine net use`

- Toon de help:

`wine net help`
