# grub-script-check

> Программа `grub-script-check` принимает файл скрипта GRUB и проверяет его на синтаксические ошибки.
> Может принимать путь как позиционный аргумент. Если путь не указан, читает из `stdin`.
> Больше информации: <https://www.gnu.org/software/grub/manual/grub/grub.html#Invoking-grub_002dscript_002dcheck>.

- Проверить указанный файл скрипта на синтаксические ошибки:

`grub-script-check {{путь/к/файлу_конфигурации_grub}}`

- Показать каждую строку ввода после прочтения:

`grub-script-check {{[-v|--verbose]}}`

- Показать справку:

`grub-script-check --help`

- Показать версию:

`grub-script-check --version`
