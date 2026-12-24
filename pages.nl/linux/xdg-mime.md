# xdg-mime

> Bevraag en beheer MIME-types volgens de XDG-standaard.
> Meer informatie: <https://portland.freedesktop.org/doc/xdg-mime.html>.

- Toon het MIME-type van een bestand:

`xdg-mime query filetype {{pad/naar/bestand}}`

- Toon de standaardapplicatie voor het openen van PNG's:

`xdg-mime query default {{image/png}}`

- Toon de standaardapplicatie voor het openen van een specifiek bestand:

`xdg-mime query default $(xdg-mime query filetype {{pad/naar/bestand}})`

- Stel imv in als standaardapplicatie voor het openen van PNG- en JPEG-afbeeldingen:

`xdg-mime default {{imv.desktop}} {{image/png}} {{image/jpeg}}`
