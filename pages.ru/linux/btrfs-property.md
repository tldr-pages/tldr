# btrfs property

> Получать, устанавливать или выводить список свойств объекта файловой системы BTRFS (файлы, каталоги, подтома, файловые системы или устройства).
> Больше информации: <https://btrfs.readthedocs.io/en/latest/btrfs-property.html>.

- Вывести список доступных свойств (и описаний) для указанного объекта btrfs:

`sudo btrfs {{[p|property]}} {{[l|list]}} {{путь/к/объекту_btrfs}}`

- Получить все свойства указанного объекта btrfs:

`sudo btrfs {{[p|property]}} {{[g|get]}} {{путь/к/объекту_btrfs}}`

- Получить свойство `label` для указанной файловой системы или устройства btrfs:

`sudo btrfs {{[p|property]}} {{[g|get]}} {{путь/к/файловой_системе_btrfs}} label`

- Получить все свойства, специфичные для типа объекта, для указанной файловой системы или устройства btrfs:

`sudo btrfs {{[p|property]}} {{[g|get]}} -t {{subvol|filesystem|inode|device}} {{путь/к/файловой_системе_btrfs}}`

- Установить свойство `compression` для указанного инода btrfs (файла или каталога):

`sudo btrfs {{[p|property]}} {{[s|set]}} {{путь/к/иноде_btrfs}} compression {{zstd|zlib|lzo|none}}`

- Установить свойство `ro` (только для чтения) для указанного подтома btrfs:

`sudo btrfs {{[p|property]}} {{[s|set]}} {{путь/к/подтому_btrfs}} ro {{true|false}}`
