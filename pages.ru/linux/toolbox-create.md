# toolbox create

> Создавать новый контейнер Toolbx.
> Больше информации: <https://manned.org/toolbox-create>.

- Создать контейнер Toolbx для определённого дистрибутива:

`toolbox create {{[-d|--distro]}} {{дистрибутив}}`

- Создать контейнер Toolbx для определённого выпуска текущего дистрибутива:

`toolbox create {{[-r|--release]}} {{выпуск}}`

- Создать контейнер Toolbx с пользовательским образом:

`toolbox create {{[-i|--image]}} {{имя}}`

- Создать контейнер Toolbx из пользовательского образа Fedora:

`toolbox create {{[-i|--image]}} {{quay.io/fedora/fedora:тег}}`

- Создать контейнер Toolbx, используя образ по умолчанию для определённого выпуска Fedora:

`toolbox create {{[-d|--distro]}} {{fedora}} {{[-r|--release]}} f{{версия}}`
