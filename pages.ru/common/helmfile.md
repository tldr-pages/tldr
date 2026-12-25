# helmfile

> Объявлять релизы Helm и связанные манифесты Kubernetes и управлять ими.
> Больше информации: <https://helmfile.readthedocs.io>.

- Установить необходимые плагины Helm:

`helmfile init`

- Просмотреть изменения, которые будут применены к кластеру:

`helmfile diff`

- Применить релизы, определённые в `helmfile.yaml`, к кластеру:

`helmfile apply`

- Синхронизировать кластер с желаемым состоянием, принудительно пересоздавая при необходимости:

`helmfile sync`

- Применить релизы для определённого окружения:

`helmfile {{[-e|--environment]}} {{dev|production|staging}} apply`

- Уничтожить все релизы, определённые в `helmfile.yaml`:

`helmfile destroy`

- Показать справку:

`helmfile {{[-h|--help]}}`

- Показать версию:

`helmfile version`
