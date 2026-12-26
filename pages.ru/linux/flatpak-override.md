# flatpak override

> Переопределять разрешения среды выполнения Flatpak-приложений.
> Примечание: Без `--user` изменяется системная установка по умолчанию. Без приложения переопределение применяется ко всем приложениям.
> Больше информации: <https://docs.flatpak.org/en/latest/flatpak-command-reference.html#flatpak-override>.

- Показать переопределения приложения:

`flatpak override --show {{com.example.app}}`

- Предоставить приложению доступ к расположению в файловой системе:

`flatpak override --filesystem {{home|host|xdg-download|путь/к/каталогу}} {{com.example.app}}`

- Предоставить приложению доступ только для чтения к каталогу:

`flatpak override --filesystem {{путь/к/каталогу}}:ro {{com.example.app}}`

- Прекратить совместное использование сети с приложением:

`flatpak override --unshare network {{com.example.app}}`

- Задать переменную окружения для приложения:

`flatpak override --env {{ПЕРЕМЕННАЯ}}={{значение}} {{com.example.app}}`

- Применить переопределение только для текущего пользователя:

`flatpak override {{[-u|--user]}} --nosocket {{wayland}} {{com.example.app}}`

- Удалить все переопределения приложения:

`flatpak override --reset {{com.example.app}}`
