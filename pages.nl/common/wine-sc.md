# wine sc

> Maak Windows-services in een Wine-prefix aan, vraag ze op en beheer ze.
> Een herimplementatie van het Windows-servicebeheercommando `sc`.
> Meer informatie: <https://gitlab.winehq.org/wine/wine/-/wikis/Commands>.

- Vraag de status van een service op:

`wine sc query {{servicenaam}}`

- Maak een nieuwe service aan vanuit een uitvoerbaar bestand (let op de spatie na `binpath=`):

`wine sc create {{servicenaam}} binpath= {{C:\pad\naar\service.exe}}`

- Start of stop een service:

`wine sc {{start|stop}} {{servicenaam}}`

- Stel de beschrijving van een service in:

`wine sc description {{servicenaam}} "{{beschrijvingstekst}}"`

- Verwijder een service:

`wine sc delete {{servicenaam}}`

- Toon de help:

`wine sc /?`
