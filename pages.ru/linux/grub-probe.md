# grub-probe

> Определять информацию об устройстве для указанного пути или устройства.
> Больше информации: <https://www.gnu.org/software/grub/manual/grub/html_node/Invoking-grub_002dprobe.html>.

- Получить модуль файловой системы GRUB для пути:

`sudo grub-probe {{[-t|--target]}} fs {{/boot/grub}}`

- Получить системное устройство, содержащее путь:

`sudo grub-probe {{[-t|--target]}} device {{/boot/grub}}`

- Получить имя диска GRUB для системного устройства:

`sudo grub-probe {{[-t|--target]}} drive {{/dev/sdX}} {{[-d|--device]}}`

- Получить UUID файловой системы:

`sudo grub-probe {{[-t|--target]}} fs_uuid {{/boot/grub}}`

- Получить метку файловой системы:

`sudo grub-probe {{[-t|--target]}} fs_label {{/boot/grub}}`

- Получить код типа раздела MBR (два шестнадцатеричных разряда):

`sudo grub-probe {{[-t|--target]}} msdos_parttype {{/dev/sdX}}`

- Определить информацию с помощью пользовательской карты устройств:

`sudo grub-probe {{[-t|--target]}} drive {{/boot/grub}} {{[-m|--device-map]}} {{путь/к/пользовательской_карте_устройств.map}}`
