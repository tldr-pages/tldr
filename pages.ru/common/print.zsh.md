# print

> Встроенная команда Z Shell (`zsh`). Выводить аргументы, аналогично `echo`.
> Смотрите также: `echo`, `printf`, `zsh`.
> Больше информации: <https://zsh.sourceforge.io/Doc/Release/Shell-Builtin-Commands.html>.

- Вывести входные данные:

`print "Hello" "World"`

- Вывести каждый аргумент с новой строки:

`print -l "Line1" "Line 2" "Line3"`

- Вывести без завершающего перевода строки:

`print -n "Hello"; print "World"`

- Включить escape-последовательности обратной косой черты:

`print -e "Line 1\nLine2"`

- Вывести аргументы так, как описано для `printf` (для большей переносимости между оболочками стоит рассмотреть использование `printf`):

`print -f "%s is %d years old.\n" "Alice" 30`
