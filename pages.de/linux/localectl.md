# localectl

> Steuert die Systemeinstellungen für Sprache (Locale) und Tastaturlayout.
> Weitere Informationen: <https://www.freedesktop.org/software/systemd/man/latest/localectl.html>.

- Zeige die aktuellen Einstellungen für System-Locale und Tastaturbelegung an:

`localectl`

- Liste verfügbare Locales auf:

`localectl list-locales`

- Setze eine System-Locale-Variable:

`localectl set-locale {{LANG}}={{de_DE.UTF-8}}`

- Liste verfügbare Tastaturbelegungen auf:

`localectl list-keymaps`

- Setze die Tastaturbelegung für Konsole und grafische Sitzungen:

`localectl set-keymap {{de}}`
