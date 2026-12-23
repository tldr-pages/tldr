# lvmpersist

> Управлять постоянными резервациями (PR) на блочных устройствах или всех PV в группе томов.
> Больше информации: <https://manned.org/lvmpersist>.

- Запустить PR на всех PV в VG с локальным ключом (монопольный доступ по умолчанию):

`lvmpersist start --ourkey {{0x1234abcd}} --vg {{имя_VG}}`

- Запустить PR для общей VG (разрешить доступ нескольким хостам):

`lvmpersist start --ourkey {{0x1234abcd}} --access {{sh}} --vg {{имя_VG}}`

- Остановить PR на VG и отменить регистрацию локального ключа:

`lvmpersist stop --ourkey {{0x1234abcd}} --vg {{имя_VG}}`

- Занять локальную VG, вытеснив другой хост, при запуске PR:

`lvmpersist start --ourkey {{0xмой_ключ}} --removekey {{0xдругой_ключ}} --vg {{имя_VG}}`

- Удалить ключ другого хоста из общей VG:

`lvmpersist remove --ourkey {{0xмой_ключ}} --removekey {{0xдругой_ключ}} --vg {{имя_VG}}`

- Показать зарегистрированные ключи и резервации для VG:

`lvmpersist read --vg {{имя_VG}}`

- Работать с определёнными устройствами вместо VG:

`lvmpersist start --ourkey {{0x1234abcd}} --device {{/dev/sdX}} --device {{/dev/mapper/mpathY}}`
