# btrfs scrub

> Выполнять scrub файловых систем btrfs для проверки целостности данных.
> Рекомендуется выполнять scrub раз в месяц.
> Больше информации: <https://btrfs.readthedocs.io/en/latest/btrfs-scrub.html>.

- Запустить scrub:

`sudo btrfs {{[sc|scrub]}} start {{путь/к/точке_монтирования_btrfs}}`

- Показать статус текущего или последнего завершённого scrub:

`sudo btrfs {{[sc|scrub]}} status {{путь/к/точке_монтирования_btrfs}}`

- Отменить текущий scrub:

`sudo btrfs {{[sc|scrub]}} {{[c|cancel]}} {{путь/к/точке_монтирования_btrfs}}`

- Возобновить ранее отменённый scrub:

`sudo btrfs {{[sc|scrub]}} {{[r|resume]}} {{путь/к/точке_монтирования_btrfs}}`

- Запустить scrub, не переводя программу в фоновый ([B]ackground) режим:

`sudo btrfs {{[sc|scrub]}} start -B {{путь/к/точке_монтирования_btrfs}}`

- Запустить scrub в тихом режиме (не выводит ошибки или статистику):

`sudo btrfs {{[sc|scrub]}} start {{[-q|--quiet]}} {{путь/к/точке_монтирования_btrfs}}`
