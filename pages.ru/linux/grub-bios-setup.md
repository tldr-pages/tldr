# grub-bios-setup

> Настраивать устройство для использования GRUB с конфигурацией BIOS.
> В большинстве случаев следует использовать `grub-install` вместо `grub-bios-setup`.
> Больше информации: <https://manned.org/grub-bios-setup>.

- Настроить устройство для загрузки с GRUB:

`grub-bios-setup {{/dev/sdX}}`

- Установить даже при обнаружении проблем:

`grub-bios-setup {{[-f|--force]}} {{/dev/sdX}}`

- Установить GRUB в указанный каталог:

`grub-bios-setup {{[-d|--directory]}} {{/boot/grub}} {{/dev/sdX}}`
