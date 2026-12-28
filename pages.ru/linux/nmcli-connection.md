# nmcli connection

> Управлять подключениями с помощью NetworkManager.
> Больше информации: <https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmcli.html#connection>.

- Вывести список всех подключений NetworkManager (показывает имя, UUID, тип и устройство):

`nmcli {{[c|connection]}}`

- Активировать подключение:

`nmcli {{[c|connection]}} {{[u|up]}} {{uuid}}`

- Деактивировать подключение:

`nmcli {{[c|connection]}} {{[d|down]}} {{uuid}}`

- Создать автонастроенное подключение с двойным стеком:

`nmcli {{[c|connection]}} {{[a|add]}} ifname {{имя_интерфейса}} type {{ethernet}} ipv4.method {{auto}} ipv6.method {{auto}}`

- Создать статическое подключение только с IPv6:

`nmcli {{[c|connection]}} {{[a|add]}} ifname {{имя_интерфейса}} type {{ethernet}} ip6 {{2001:db8::2/64}} gw6 {{2001:db8::1}} ipv6.dns {{2001:db8::1}} ipv4.method {{ignore}}`

- Создать статическое подключение только с IPv4:

`nmcli {{[c|connection]}} {{[a|add]}} ifname {{имя_интерфейса}} type {{ethernet}} ip4 {{10.0.0.7/8}} gw4 {{10.0.0.1}} ipv4.dns {{10.0.0.1}} ipv6.method {{ignore}}`

- Создать VPN-подключение с помощью OpenVPN из файла OVPN:

`nmcli {{[c|connection]}} {{[i|import]}} type {{openvpn}} file {{путь/к/конфигурации_vpn.ovpn}}`
