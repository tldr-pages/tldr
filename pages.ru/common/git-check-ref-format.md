# git check-ref-format

> Проверять, является ли имя ссылки допустимым, и завершать работу с ненулевым статусом, если нет.
> Больше информации: <https://git-scm.com/docs/git-check-ref-format>.

- Проверить формат указанного имени ссылки:

`git check-ref-format {{refs/head/имя_ссылки}}`

- Вывести имя последней извлечённой ветки:

`git check-ref-format --branch @{-1}`

- Нормализовать имя ссылки:

`git check-ref-format --normalize {{refs/head/имя_ссылки}}`
