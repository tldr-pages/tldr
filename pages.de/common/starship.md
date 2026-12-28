# starship

> Der minimale, blitzschnelle und grenzenlos anpassbare Prompt für jede Shell.
> Einige Unterbefehle wie `init` haben ihre eigene Nutzungsdokumentation.
> Weitere Informationen: <https://starship.rs/>.

- Gib den Starship-Integrationscode für die angegebene Shell aus:

`starship init {{bash|elvish|fish|ion|powershell|tcsh|zsh|nu|xonsh|cmd}}`

- Erkläre jeden Teil des aktuellen Prompts und zeige die benötigte Renderzeit an:

`starship explain`

- Gib die berechnete Starship-Konfiguration aus (verwende `--default`, um stattdessen die Standardkonfiguration auszugeben):

`starship print-config`

- Liste unterstützte Module auf:

`starship module --list`

- Bearbeite die Starship-Konfiguration im Standardeditor:

`starship config`

- Erstelle ein vorausgefülltes GitHub-Bug-Report-Issue mit Informationen zu System und Starship-Konfiguration:

`starship bug-report`

- Gib das Autovervollständigungs-Skript für die angegebene Shell aus:

`starship completions {{bash|elvish|fish|powershell|zsh}}`

- Zeige die Hilfe für einen Unterbefehl an:

`starship {{unterbefehl}} --help`
