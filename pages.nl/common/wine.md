# wine

> Voer Windows-uitvoerbare bestanden uit op Unix-gebaseerde systemen.
> Sommige subcommando's zoals `net`, `reg`, `sc`, `start` en `uninstaller` hebben hun eigen documentatie.
> Zie ook: `wineboot`, `winecfg`, `winepath`, `wineserver`, `winetricks`.
> Meer informatie: <https://gitlab.winehq.org/wine/wine/-/wikis/Commands>.

- Voer een specifiek programma uit in de `wine`-omgeving:

`wine {{commando}}`

- Voer een specifiek programma uit in een aangepaste Wine-prefix:

`WINEPREFIX={{pad/naar/prefix}} wine {{pad/naar/programma.exe}}`

- Voer een specifiek programma uit op de achtergrond:

`wine start {{commando}}`

- Installeer/verwijder een MSI-pakket:

`wine msiexec /{{i|x}} {{pad/naar/pakket.msi}}`

- Voer een ingebouwde Windows-applicatie uit:

`wine {{explorer|notepad|write|regedit|control|taskmgr}}`

- Open een virtueel Wine-bureaublad:

`wine explorer /desktop={{shell}},{{1920x1080}}`

- Voer de configuratietool uit:

`wine winecfg`

- Voeg een registersleutel toe:

`wine reg add '{{pad\naar\registersleutel}}' /v {{Waardenaam}} /t {{REG_SZ|REG_BINARY|REG_DWORD|...}} /d '{{gegevens}}'`
