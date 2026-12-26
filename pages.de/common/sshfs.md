# sshfs

> Dateisystem Client für SSH.
> Weitere Informationen: <https://github.com/libfuse/sshfs/blob/master/sshfs.rst>.

- Hänge ein externes Verzeichnis ein:

`sshfs {{benutzername}}@{{externer_server}}:{{externes_verzeichnis}} {{lokales_einhänge_verzeichnis}}`

- Hänge ein externes Verzeichnis aus:

`umount {{lokaler_einhänge_verzeichnis}}`

- Hänge ein externes Verzeichnis unter einem bestimmten Port ein:

`sshfs {{benutzername}}@{{externer_server}}:{{externes_verzeichnis}} -p {{2222}} {{lokales_einhänge_verzeichnis}}`

- Verwende Komprimierung:

`sshfs {{benutzername}}@{{externer_server}}:{{externes_verzeichnis}} -C {{lokales_einhänge_verzeichnis}}`

- Folge symbolischen Links:

`sshfs -o follow_symlinks {{benutzername}}@{{externer_server}}:{{externes_verzeichnis}} {{lokaler_einhänge_verzeichnis}}`
