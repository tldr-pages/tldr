# grub-install

> Устанавливать GRUB на устройство.
> Больше информации: <https://www.gnu.org/software/grub/manual/grub/grub.html#Installing-GRUB-using-grub_002dinstall>.

- Установить GRUB на систему с BIOS:

`sudo grub-install {{путь/к/устройству}}`

- Установить GRUB на систему с BIOS с указанием архитектуры:

`sudo grub-install --target {{i386-pc}} {{путь/к/устройству}}`

- Установить GRUB на систему с UEFI:

`sudo grub-install --efi-directory {{путь/к/каталогу_efi}}`

- Установить GRUB на систему с UEFI с указанием архитектуры и текста меню загрузки:

`sudo grub-install --target {{x86_64-efi}} --efi-directory {{путь/к/каталогу_efi}} --bootloader-id {{GRUB}}`

- Установить GRUB с предварительной загрузкой определённых модулей:

`sudo grub-install --target {{x86_64-efi}} --efi-directory {{путь/к/каталогу_efi}} --modules "{{part_gpt part_msdos}}"`

- Показать справку:

`grub-install {{[-?|--help]}}`
