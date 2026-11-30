# aa-unconfined

> Показывать процессы с открытыми TCP/UDP-портами без загруженных профилей AppArmor.
> Больше информации: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-unconfined.8>.

- Показать неограниченные процессы, используя команду `ss` (по умолчанию):

`sudo aa-unconfined`

- Использовать `netstat` вместо `ss` для обнаружения открытых сетевых сокетов:

`sudo aa-unconfined --with-netstat`

- Показать все процессы из `/proc` с TCP/UDP-портами и без профилей AppArmor (более подробно):

`sudo aa-unconfined --paranoid`

- Показать справку:

`aa-unconfined {{[-h|--help]}}`
