# pueue add

> Zet een taak in de wachtrij voor uitvoering.
> Meer informatie: <https://github.com/Nukesor/pueue#how-to-use-it>.

- Voeg een willekeurig commando toe aan de standaardwachtrij:

`pueue add {{commando}}`

- Geef een lijst met vlaggen of argumenten mee aan een commando bij het toevoegen aan de wachtrij:

`pueue add -- {{commando --arg -f}}`

- Voeg een commando toe, maar start het niet als het het eerste in een wachtrij is:

`pueue add {{[-s|--stashed]}} -- {{rsync --archive --compress /lokale/map /externe/map}}`

- Voeg een commando toe aan een groep en start het direct, zie `pueue group` om groepen te beheren:

`pueue add {{[-i|--immediate]}} {{[-g|--group]}} "{{cpu_intensief}}" -- {{ffmpeg -i invoer.mp4 frame_%d.png}}`

- Voeg een commando toe en start het nadat commando's 9 en 12 succesvol zijn voltooid:

`pueue add {{[-a|--after]}} 9 12 {{[-g|--group]}} "{{torrents}}" -- {{transmission-cli torrentbestand.torrent}}`

- Voeg een commando met een label toe nadat enige vertraging is verstreken, zie `pueue enqueue` voor geldige datum-/tijdnotaties:

`pueue add {{[-l|--label]}} "{{groot bestand comprimeren}}" {{[-d|--delay]}} "{{wednesday 10:30pm}}" -- "{{7z a gecomprimeerd_bestand.7z groot_bestand.xml}}"`
