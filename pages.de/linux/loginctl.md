# loginctl

> Verwaltet den systemd-Anmeldemanager.
> Siehe auch: `lslogins`.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/loginctl.html>.

- Zeige alle aktuellen Sitzungen an:

`loginctl`

- Zeige alle Eigenschaften einer bestimmten Sitzung an:

`loginctl show-session {{sitzungs_id}} {{[-a|--all]}}`

- Zeige alle Eigenschaften eines bestimmten Benutzers an:

`loginctl show-user {{benutzername}}`

- Zeige eine bestimmte Eigenschaft eines Benutzers an:

`loginctl show-user {{benutzername}} {{[-p|--property]}} {{eigenschaftsname}}`

- Führe einen `loginctl`-Befehl auf einem entfernten Host aus:

`loginctl list-users {{[-H|--host]}} {{hostname}}`

- Melde einen Benutzer in allen seinen Sitzungen ab:

`loginctl terminate-user {{benutzername}}`

- Zeige die Hilfe an:

`loginctl {{[-h|--help]}}`
