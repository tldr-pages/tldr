# podman login

> Выполнять вход в реестр контейнеров.
> Примечание: путь к файлу авторизации по умолчанию в Linux — `$XDG_RUNTIME_DIR/containers/auth.json`, который обычно хранится в `tmpfs` (в оперативной памяти).
> Больше информации: <https://docs.podman.io/en/latest/markdown/podman-login.1.html>.

- Войти в реестр (непостоянно в Linux; постоянно в Windows/macOS):

`podman login {{registry.example.org}}`

- Войти в реестр с постоянным хранением в Linux:

`podman login --authfile $HOME/.config/containers/auth.json {{registry.example.org}}`

- Войти в незащищённый (HTTP) реестр:

`podman login --tls-verify false {{registry.example.org}}`
