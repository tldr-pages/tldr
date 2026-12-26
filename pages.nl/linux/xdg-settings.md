# xdg-settings

> Beheer instellingen van XDG-compatibele desktopomgevingen.
> Meer informatie: <https://portland.freedesktop.org/doc/xdg-settings.html>.

- Toon de standaardwebbrowser:

`xdg-settings get default-web-browser`

- Stel de standaardwebbrowser in op Firefox:

`xdg-settings set default-web-browser {{firefox.desktop}}`

- Stel Evolution in als standaardafhandelaar van het mail-URL-schema:

`xdg-settings set default-url-scheme-handler mailto {{evolution.desktop}}`

- Stel de standaard-PDF-viewer in:

`xdg-settings set {{pdf-viewer.desktop}}`

- Toon help:

`xdg-settings --help`
