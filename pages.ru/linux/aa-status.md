# aa-status

> Показывать загруженные модули AppArmor.
> Смотрите также: `aa-complain`, `aa-disable`, `aa-enforce`.
> Больше информации: <https://gitlab.com/apparmor/apparmor/-/wikis/manpage_aa-status.8>.

- Проверить статус:

`sudo aa-status`

- Показать статус в формате JSON:

`sudo aa-status --json`

- Показать статус в удобочитаемом формате JSON:

`sudo aa-status --pretty-json`

- Показать количество загруженных политик:

`sudo aa-status --profiled`

- Показать количество загруженных политик в принудительном режиме:

`sudo aa-status --enforced`

- Показать количество загруженных политик в режиме предупреждений:

`sudo aa-status --complaining`

- Показать количество загруженных политик в принудительном режиме, завершающих задачи:

`sudo aa-status --kill`
