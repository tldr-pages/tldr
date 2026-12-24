# grub-editenv

> Редактировать переменные окружения GRUB.
> Больше информации: <https://www.gnu.org/software/grub/manual/grub/grub.html>.

- Задать загрузочную запись по умолчанию (при условии, что загрузочная запись уже существует):

`grub-editenv /boot/grub/grubenv set default={{Ubuntu}}`

- Показать все переменные окружения GRUB:

`grub-editenv /boot/grub/grubenv list`

- Сбросить переменную `saved_entry` на значение по умолчанию:

`grub-editenv /boot/grub/grubenv unset saved_entry`
