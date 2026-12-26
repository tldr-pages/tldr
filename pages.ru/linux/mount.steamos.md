# mount.steamos

> Монтировать или размонтировать разделы файловой системы SteamOS.
> Больше информации: <https://gitlab.com/users/evlaV/projects>.

- Смонтировать все необходимые разделы с устройства в целевой каталог:

`sudo mount.steamos {{/dev/sdX}} {{/mnt}}`

- Смонтировать с опциями для исключения определённых разделов (например, `/home`, оверлеи):

`sudo mount.steamos {{[-o|--options]}} nohome,nooverlay {{/dev/sdX}} {{/mnt}}`

- Размонтировать все разделы, смонтированные в целевом каталоге:

`sudo mount.steamos -u {{/mnt}}`

- Показать справку:

`mount.steamos {{[-h|--help]}}`
