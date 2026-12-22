# grub-mkimage

> Создавать загрузочный образ GRUB.
> Больше информации: <https://man.archlinux.org/man/grub-mkimage.1>.

- Создать образ GRUB для системы с UEFI, включив определённые модули:

`grub-mkimage {{[-O|--format]}} {{x86_64-efi}} {{[-p|--prefix]}} {{/boot/grub}} {{[-o|--output]}} {{путь/к/grub.efi}} {{part_gpt ext2}}`

- Создать образ ядра для системы с BIOS, включив указанные модули:

`grub-mkimage {{[-O|--format]}} {{i386-pc}} {{[-p|--prefix]}} {{/boot/grub}} {{[-o|--output]}} {{путь/к/core.img}} {{biosdisk part_msdos ext2}}`

- Встроить файл конфигурации в образ:

`grub-mkimage {{[-O|--format]}} {{x86_64-efi}} {{[-p|--prefix]}} {{/boot/grub}} {{[-c|--config]}} {{путь/к/embedded.cfg}} {{[-o|--output]}} {{путь/к/grub.efi}} {{part_gpt ext2}}`

- Использовать образы и модули GRUB из указанного каталога:

`grub-mkimage {{[-d|--directory]}} {{/usr/lib/grub/x86_64-efi}} {{[-O|--format]}} {{x86_64-efi}} {{[-p|--prefix]}} {{/boot/grub}} {{[-o|--output]}} {{путь/к/grub.efi}} {{part_gpt ext2}}`

- Вывести подробные сообщения при создании образа:

`grub-mkimage {{[-v|--verbose]}} {{[-O|--format]}} {{x86_64-efi}} {{[-p|--prefix]}} {{/boot/grub}} {{[-o|--output]}} {{путь/к/grub.efi}} {{part_gpt ext2}}`

- Показать справку:

`grub-mkimage {{[-?|--help]}}`

- Показать версию:

`grub-mkimage {{[-V|--version]}}`
