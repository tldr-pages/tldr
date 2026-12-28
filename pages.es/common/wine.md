# wine

> Ejecuta archivos ejecutables de Windows en sistemas basados en Unix.
> Algunos subcomandos, como `net`, `reg`, `sc`, `start` y `uninstaller`, cuentan con su propia documentación de uso.
> Vea también: `wineboot`, `winecfg`, `winepath`, `wineserver`, `winetricks`.
> Más información: <https://gitlab.winehq.org/wine/wine/-/wikis/Commands>.

- Ejecuta un programa específico dentro del entorno `wine`:

`wine {{comando}}`

- Ejecuta un programa específico en un prefijo personalizado de Wine:

`WINEPREFIX={{ruta/al/prefijo}} wine {{ruta/al/programa.exe}}`

- Ejecuta un programa específico en segundo plano:

`wine start {{comando}}`

- Instala o desinstala un paquete MSI:

`wine msiexec /{{i|x}} {{ruta/al/paquete.msi}}`

- Ejecuta una aplicación integrada de Windows:

`wine {{explorer|notepad|write|regedit|control|taskmgr}}`

- Abre un escritorio virtual de Wine:

`wine explorer /desktop={{shell}},{{1920x1080}}`

- Ejecuta la herramienta de configuración:

`wine winecfg`

- Añade una clave del Registro:

`wine reg add '{{ruta\a\la\clave_del_registro}}' /v {{Nombre_del_valor}} /t {{REG_SZ|REG_BINARY|REG_DWORD|...}} /d '{{datos}}'`
