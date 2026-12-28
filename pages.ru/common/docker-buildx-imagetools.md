# docker buildx imagetools

> Работать с образами в реестре, например объединять одноплатформенные образы в мультиплатформенный.
> Больше информации: <https://docs.docker.com/reference/cli/docker/buildx/imagetools>.

- Показать подробности образа в реестре, включая его платформы:

`docker buildx imagetools inspect {{образ:тег}}`

- Показать необработанный JSON-манифест образа:

`docker buildx imagetools inspect --raw {{образ:тег}}`

- Показать манифест образа в формате JSON с использованием шаблона Go:

`docker buildx imagetools inspect --format "\{\{json .Manifest\}\}" {{образ:тег}}`

- Создать мультиплатформенный образ из существующих одноплатформенных образов в реестре:

`docker buildx imagetools create {{[-t|--tag]}} {{образ:тег}} {{образ:тег_amd64}} {{образ:тег_arm64}}`

- Скопировать образ в другой тег или реестр без его скачивания:

`docker buildx imagetools create {{[-t|--tag]}} {{registry.example.com/образ:тег}} {{образ:тег}}`

- Показать результирующий манифест без его отправки:

`docker buildx imagetools create --dry-run {{[-t|--tag]}} {{образ:тег}} {{исходный_образ1:тег исходный_образ2:тег ...}}`

- Добавить новые источники к существующему мультиплатформенному образу:

`docker buildx imagetools create --append {{[-t|--tag]}} {{образ:тег}} {{исходный_образ:тег}}`

- Создать образ только с определёнными платформами мультиплатформенного исходного образа:

`docker buildx imagetools create {{[-p|--platform]}} {{linux/amd64,linux/arm64,...}} {{[-t|--tag]}} {{образ:тег}} {{исходный_образ:тег}}`
