# xdg-settings

> Управлять настройками XDG-совместимых окружений рабочего стола.
> Больше информации: <https://portland.freedesktop.org/doc/xdg-settings.html>.

- Показать веб-браузер по умолчанию:

`xdg-settings get default-web-browser`

- Задать Firefox как веб-браузер по умолчанию:

`xdg-settings set default-web-browser {{firefox.desktop}}`

- Задать Evolution как обработчик схемы URL для почты по умолчанию:

`xdg-settings set default-url-scheme-handler mailto {{evolution.desktop}}`

- Задать просмотрщик PDF-документов по умолчанию:

`xdg-settings set {{pdf-viewer.desktop}}`

- Показать справку:

`xdg-settings --help`
