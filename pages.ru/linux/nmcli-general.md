# nmcli general

> Управлять общими настройками NetworkManager.
> Больше информации: <https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmcli.html#general>.

- Показать общий статус NetworkManager:

`nmcli {{[g|general]}}`

- Показать имя хоста текущего устройства:

`nmcli {{[g|general]}} {{[h|hostname]}}`

- Изменить имя хоста текущего устройства:

`sudo nmcli {{[g|general]}} {{[h|hostname]}} {{новое_имя_хоста}}`

- Показать разрешения NetworkManager:

`nmcli {{[g|general]}} {{[p|permissions]}}`

- Показать текущий уровень и домены журналирования:

`nmcli {{[g|general]}} {{[l|logging]}}`

- Задать уровень и/или домены журналирования (см. `man NetworkManager.conf` для всех доступных доменов):

`sudo nmcli {{[g|general]}} {{[l|logging]}} {{[l|level]}} {{INFO|OFF|ERR|WARN|DEBUG|TRACE}} domain {{домен_1,домен_2,...}}`
