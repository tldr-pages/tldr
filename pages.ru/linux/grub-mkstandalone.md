# grub-mkstandalone

> Генерировать автономный образ GRUB, содержащий все модули (и опционально файлы, такие как grub.cfg) на диске в памяти.
> Больше информации: <https://man.archlinux.org/man/grub-mkstandalone.1>.

- Создать автономный образ GRUB для системы с UEFI, встроив файл конфигурации:

`grub-mkstandalone {{[-O|--format]}} {{x86_64-efi}} {{[-o|--output]}} {{путь/к/grub.efi}} "boot/grub/grub.cfg={{путь/к/grub.cfg}}"`

- Предварительно загрузить определённые модули:

`grub-mkstandalone {{[-O|--format]}} {{x86_64-efi}} --modules "{{part_gpt ext2}}" --output {{путь/к/grub.efi}} "boot/grub/grub.cfg={{путь/к/grub.cfg}}"`

- Вывести подробные сообщения при создании образа:

`grub-mkstandalone {{[-v|--verbose]}} {{[-O|--format]}} {{x86_64-efi}} {{[-o|--output]}} {{путь/к/grub.efi}} "boot/grub/grub.cfg={{путь/к/grub.cfg}}"`

- Показать справку:

`grub-mkstandalone {{[-?|--help]}}`

- Показать версию:

`grub-mkstandalone {{[-V|--version]}}`
