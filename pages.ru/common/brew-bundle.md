# brew bundle

> Бандлер для Homebrew, Homebrew Cask и Mac App Store.
> Больше информации: <https://docs.brew.sh/Manpage#bundle-subcommand>.

- Установить пакеты из Brewfile по текущему пути:

`brew bundle`

- Установить пакеты из конкретного Brewfile по конкретному пути:

`brew bundle --file {{путь/к/файлу}}`

- Создать Brewfile из всех установленных пакетов:

`brew bundle dump`

- Удалить все формулы, не перечисленные в Brewfile:

`brew bundle cleanup --force`

- Проверить, есть ли что-нибудь для установки или обновления в Brewfile:

`brew bundle check`

- Вывести список всех записей в Brewfile:

`brew bundle list --all`
