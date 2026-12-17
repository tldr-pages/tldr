# grub-mkrescue

> Создавать загрузочный образ GRUB для CD/USB/дискеты.
> Больше информации: <https://www.gnu.org/software/grub/manual/grub/grub.html#Invoking-grub_002dmkrescue>.

- Создать загрузочный ISO из текущего каталога и сохранить как `grub.iso`:

`grub-mkrescue --output {{grub.iso}} .`

- Создать ISO, используя файлы GRUB из пользовательского каталога:

`grub-mkrescue --directory {{/usr/lib/grub/i386-pc}} --output {{grub.iso}} {{путь/к/источнику}}`

- Использовать сжатие для файлов GRUB при сборке образа, значение `no` отключает сжатие:

`grub-mkrescue --compress {{no|xz|gz|lzo}} --output {{grub.iso}} {{путь/к/источнику}}`

- Отключить интерфейс командной строки GRUB в сгенерированном образе:

`grub-mkrescue --disable-cli --output {{grub.iso}} {{путь/к/источнику}}`

- Предварительно загрузить определённые модули GRUB в образ:

`grub-mkrescue --modules "{{part_gpt iso9660}}" --output {{grub.iso}} {{путь/к/источнику}}`

- Передать дополнительные параметры непосредственно в `xorriso`:

`grub-mkrescue --output {{grub.iso}} -- {{-volid}} {{имя_тома}} {{путь/к/источнику}}`

- Показать справку:

`grub-mkrescue {{[-?|--help]}}`

- Показать версию:

`grub-mkrescue --version`
