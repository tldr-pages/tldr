# nmcli radio

> Показывать статус радиопереключателей или включать/отключать их с помощью NetworkManager.
> Больше информации: <https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmcli.html#radio>.

- Показать статус Wi-Fi:

`nmcli {{[r|radio]}} {{[w|wifi]}}`

- Включить или выключить Wi-Fi:

`nmcli {{[r|radio]}} {{[w|wifi]}} {{on|off}}`

- Показать статус WWAN:

`nmcli {{[r|radio]}} {{[ww|wwan]}}`

- Включить или выключить WWAN:

`nmcli {{[r|radio]}} {{[ww|wwan]}} {{on|off}}`

- Показать статус обоих переключателей:

`nmcli {{[r|radio]}}`

- Включить или выключить оба переключателя:

`nmcli {{[r|radio]}} {{[a|all]}} {{on|off}}`
