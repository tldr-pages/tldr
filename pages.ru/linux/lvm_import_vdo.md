# lvm_import_vdo

> Импортировать том VDO, созданный менеджером VDO, в логический том под управлением LVM (необратимо).
> Больше информации: <https://manned.org/lvm_import_vdo>.

- Импортировать том VDO с автоматическими именами для VG/LV:

`lvm_import_vdo {{/dev/mapper/vdo_volume}}`

- Импортировать и задать имя целевого VG/LV:

`lvm_import_vdo {{[-n|--name]}} {{имя_VG/имя_LV}} {{/dev/mapper/vdo_volume}}`

- Смоделировать импорт, показав, что будет сделано, без изменения чего-либо:

`lvm_import_vdo --dry-run {{/dev/mapper/vdo_volume}}`

- Конвертировать на месте без использования временного снимка (менее безопасно):

`lvm_import_vdo --no-snapshot {{/dev/mapper/vdo_volume}}`

- Конвертировать том VDO с подробным выводом и автоматически ответить «да» на запросы:

`lvm_import_vdo {{[-v|--verbose]}} {{[-y|--yes]}} {{/dev/mapper/vdo_volume}}`

- Использовать файл конфигурации менеджера VDO при импорте:

`lvm_import_vdo --vdo-config {{путь/к/vdo.conf}} {{/dev/mapper/vdo_volume}}`
