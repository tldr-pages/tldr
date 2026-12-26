# duti

> Lege unter macOS Standardprogramme für Dokumenttypen und URL-Schemata fest.
> Siehe auch: `osascript`.
> Weitere Informationen: <https://github.com/moretension/duti>.

- Lege Safari als Standardprogramm für HTML-Dokumente fest:

`duti -s {{com.apple.Safari}} {{public.html}} all`

- Lege VLC als Standardplayer für Dateien mit der Endung `.m4v` fest:

`duti -s {{org.videolan.vlc}} {{m4v}} viewer`

- Lege den Finder als Standardprogramm für das URL-Schema ftp:// fest:

`duti -s {{com.apple.Finder}} "{{ftp}}"`

- Zeige Details zum Standardprogramm für eine bestimmte Dateiendung an:

`duti -x {{ext}}`

- Zeige das Standardprogramm für einen bestimmten UTI an:

`duti -d {{uti}}`

- Zeige alle Programme an, die einem bestimmten UTI zugeordnet sind:

`duti -l {{uti}}`
