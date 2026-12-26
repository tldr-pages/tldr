# git check-mailmap

> Показывать канонические имена и адреса электронной почты контактов.
> Больше информации: <https://git-scm.com/docs/git-check-mailmap>.

- Найти каноническое имя, связанное с адресом электронной почты:

`git check-mailmap {{email@example.com}}`

- Использовать указанный файл mailmap в дополнение к файлам по умолчанию:

`git check-mailmap --mailmap-file {{путь/к/файлу}} {{email@example.com}}`
