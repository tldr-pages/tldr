# nmcli device

> Управлять сетевыми интерфейсами и устанавливать новые Wi-Fi подключения с помощью NetworkManager.
> Больше информации: <https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmcli.html#device>.

- Вывести статусы всех сетевых интерфейсов:

`nmcli {{[d|device]}}`

- Вывести доступные точки доступа Wi-Fi:

`nmcli {{[d|device]}} {{[w|wifi]}}`

- Подключиться к сети Wi-Fi с указанным SSID (будет запрошен пароль):

`nmcli {{[d|device]}} {{[w|wifi]}} {{[c|connect]}} {{ssid}} {{[-a|--ask]}}`

- Создать хотспот Wi-Fi:

`nmcli {{[d|device]}} {{[w|wifi]}} {{[ho|hotspot]}} ifname {{wlan0}} ssid "{{SSID_хотспота}}" password "{{пароль}}"`

- Вывести пароль и QR-код для текущей сети Wi-Fi:

`nmcli {{[d|device]}} {{[w|wifi]}} {{[s|show-password]}}`

- Вывести подробную информацию об устройстве:

`nmcli {{[d|device]}} {{[sh|show]}} {{wlan0}}`
