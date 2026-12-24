# xdg-user-dirs-update

> Обновлять пользовательские каталоги XDG.
> Смотрите также: `xdg-user-dir`.
> Больше информации: <https://manned.org/xdg-user-dirs-update>.

- Изменить каталог DESKTOP XDG на указанный каталог:

`xdg-user-dirs-update --set DESKTOP "/{{путь/к/каталогу}}"`

- Создать все отсутствующие каталоги:

`xdg-user-dirs-update --force`

- Записать результат в указанный файл вместо файла `user-dirs.dirs`:

`xdg-user-dirs-update --dummy-output "{{путь/к/выходному_файлу}}" --set {{пользовательский_каталог_xdg}} "/{{путь/к/каталогу}}"`
