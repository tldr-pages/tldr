# ufw show

> Показывать информацию о работающем межсетевом экране.
> Больше информации: <https://manned.org/ufw>.

- Показать добавленные правила в том же формате, в котором они были введены:

`sudo ufw show added`

- Показать прослушиваемые порты и правила, которые к ним применяются:

`sudo ufw show listening`

- Показать все цепочки и правила `iptables` работающего межсетевого экрана:

`sudo ufw show raw`

- Показать конкретную часть работающего набора правил:

`sudo ufw show {{builtins|before-rules|user-rules|after-rules|logging-rules}}`
