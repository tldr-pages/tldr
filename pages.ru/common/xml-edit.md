# xml edit

> Редактировать XML-документ.
> Больше информации: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139594320>.

- Удалить элементы, соответствующие XPATH, из XML-документа:

`xml {{[ed|edit]}} {{[-d|--delete]}} "{{XPATH1}}" {{путь/к/вводу.xml|uri}}`

- Переместить узел элемента XML-документа из XPATH1 в XPATH2:

`xml {{[ed|edit]}} {{[-m|--move]}} "XPATH1" "XPATH2" {{путь/к/вводу.xml|uri}}`

- Переименовать все атрибуты с именем "id" в "ID":

`xml {{[ed|edit]}} {{[-r|--rename]}} "//*/@id" -v "ID" {{путь/к/вводу.xml|uri}}`

- Переименовать подэлементы элемента "table" с именем "rec" в "record":

`xml {{[ed|edit]}} {{[-r|--rename]}} "/xml/table/rec" -v "record" {{путь/к/вводу.xml|uri}}`

- Обновить запись XML-таблицы с "id=3" до значения "id=5":

`xml {{[ed|edit]}} {{[-u|--update]}} "xml/table/rec[@id=3]/@id" {{[-v|--value]}} 5 {{путь/к/вводу.xml|uri}}`

- Показать справку:

`xml {{[ed|edit]}} {{[-h|--help]}}`
