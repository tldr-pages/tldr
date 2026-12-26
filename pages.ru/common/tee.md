# tee

> Читать из `stdin` и записывать в `stdout` и в файлы (или передавать командам).
> Больше информации: <https://www.gnu.org/software/coreutils/manual/html_node/tee-invocation.html>.

- Скопировать `stdin` в каждый указанный файл, а также вывести в `stdout`:

`echo "example" | tee {{путь/к/файлу}}`

- Дописать в указанные файлы, не перезаписывая их:

`echo "example" | tee {{[-a|--append]}} {{путь/к/файлу}}`

- Вывести `stdin` на терминал, а также передать его по конвейеру другой программе для дальнейшей обработки:

`echo "example" | tee {{/dev/tty}} | {{xargs printf "[%s]"}}`

- Создать каталог с именем «example», подсчитать количество символов в «example» и вывести «example» на терминал:

`echo "example" | tee >(xargs mkdir) >(wc {{[-c|--bytes]}})`
