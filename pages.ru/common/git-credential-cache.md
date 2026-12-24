# git credential-cache

> Помощник Git для временного хранения паролей в памяти.
> Больше информации: <https://git-scm.com/docs/git-credential-cache>.

- Сохранить учётные данные Git на определённое время:

`git config credential.helper 'cache --timeout={{время_в_секундах}}'`
