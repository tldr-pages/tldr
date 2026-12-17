# grub2-mkpasswd-pbkdf2

> Генерировать хешированный пароль для GRUB.
> Больше информации: <https://manned.org/grub2-mkpasswd-pbkdf2>.

- Создать хеш пароля для GRUB 2 с помощью PBKDF2 и вывести его в `stdout`:

`sudo grub2-mkpasswd-pbkdf2 {{[-c|--iteration-count]}} {{количество_итераций_pbkdf2}} {{[-s|--salt]}} {{длина_соли}}`
