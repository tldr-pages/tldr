# podman machine

> Создавать виртуальные машины с Podman и управлять ими.
> Включено в Podman версии 4 и выше.
> Больше информации: <https://docs.podman.io/en/latest/markdown/podman-machine.1.html>.

- Вывести список существующих машин:

`podman machine {{[ls|list]}}`

- Создать новую машину по умолчанию:

`podman machine init`

- Создать новую машину с указанным именем:

`podman machine init {{имя}}`

- Создать новую машину с другими ресурсами:

`podman machine init --cpus {{4}} --memory {{4096}} --disk-size {{50}}`

- Запустить или остановить машину:

`podman machine {{start|stop}} {{имя}}`

- Подключиться к запущенной машине по SSH:

`podman machine ssh {{имя}}`

- Показать информацию о машине:

`podman machine inspect {{имя}}`
