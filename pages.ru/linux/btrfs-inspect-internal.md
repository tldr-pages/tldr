# btrfs inspect-internal

> Запрашивать внутреннюю информацию файловой системы btrfs.
> Больше информации: <https://btrfs.readthedocs.io/en/latest/btrfs-inspect-internal.html>.

- Вывести информацию о суперблоке:

`sudo btrfs {{[i|inspect-internal]}} {{[dump-s|dump-super]}} {{путь/к/разделу}}`

- Вывести информацию о суперблоке и всех его копиях:

`sudo btrfs {{[i|inspect-internal]}} {{[dump-s|dump-super]}} {{[-a|--all]}} {{путь/к/разделу}}`

- Вывести информацию о метаданных файловой системы:

`sudo btrfs {{[i|inspect-internal]}} {{[dump-t|dump-tree]}} {{путь/к/разделу}}`

- Вывести список файлов в `n`-й иноде:

`sudo btrfs {{[i|inspect-internal]}} {{[i|inode-resolve]}} {{n}} {{путь/к/точке_монтирования_btrfs}}`

- Вывести список файлов по заданному логическому адресу:

`sudo btrfs {{[i|inspect-internal]}} {{[lo|logical-resolve]}} {{логический_адрес}} {{путь/к/точке_монтирования_btrfs}}`

- Вывести статистику деревьев root, extent, csum и fs:

`sudo btrfs {{[i|inspect-internal]}} {{[t|tree-stats]}} {{путь/к/разделу}}`
