# xdg-desktop-menu

> Устанавливать или удалять элементы меню рабочего стола.
> Больше информации: <https://manned.org/xdg-desktop-menu>.

- Установить приложение в систему меню рабочего стола:

`xdg-desktop-menu install {{путь/к/файлу.desktop}}`

- Установить приложение в систему меню рабочего стола с отключённой проверкой префикса поставщика:

`xdg-desktop-menu install --novendor {{путь/к/файлу.desktop}}`

- Удалить приложение из системы меню рабочего стола:

`xdg-desktop-menu uninstall {{путь/к/файлу.desktop}}`

- Принудительно обновить систему меню рабочего стола:

`xdg-desktop-menu forceupdate --mode {{user|system}}`
