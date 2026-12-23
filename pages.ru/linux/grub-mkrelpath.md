# grub-mkrelpath

> Преобразовывать системный путь в путь относительно корня файловой системы для GRUB.
> Больше информации: <https://www.gnu.org/software/grub/manual/grub/html_node/Invoking-grub_002dmkrelpath.html>.

- Вывести путь GRUB для файла:

`grub-mkrelpath {{путь/к/файлу}}`

- Вывести путь GRUB для файла на отдельно смонтированной файловой системе:

`grub-mkrelpath {{/mnt/partition/путь/к/файлу}}`
