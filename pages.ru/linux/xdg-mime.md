# xdg-mime

> Запрашивать и управлять MIME-типами в соответствии со стандартом XDG.
> Больше информации: <https://portland.freedesktop.org/doc/xdg-mime.html>.

- Показать MIME-тип файла:

`xdg-mime query filetype {{путь/к/файлу}}`

- Показать приложение по умолчанию для открытия PNG:

`xdg-mime query default {{image/png}}`

- Показать приложение по умолчанию для открытия определённого файла:

`xdg-mime query default $(xdg-mime query filetype {{путь/к/файлу}})`

- Задать imv как приложение по умолчанию для открытия изображений PNG и JPEG:

`xdg-mime default {{imv.desktop}} {{image/png}} {{image/jpeg}}`
