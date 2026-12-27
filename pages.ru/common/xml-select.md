# xml select

> Выбирать из XML-документов с помощью XPATH.
> Подсказка: используйте `xml elements` для отображения XPATH XML-документа.
> Больше информации: <https://xmlstar.sourceforge.net/doc/UG/xmlstarlet-ug.html#idm47077139652416>.

- Выбрать все элементы, соответствующие "XPATH1", и вывести значение их подэлемента "XPATH2":

`xml {{[sel|select]}} {{[-t|--template]}} {{[-m|--match]}} "{{XPATH1}}" {{[-v|--value-of]}} "{{XPATH2}}" {{путь/к/вводу.xml|uri}}`

- Сопоставить "XPATH1" и вывести значение "XPATH2" как текст с переводами строк:

`xml {{[sel|select]}} {{[-T|--text]}} {{[-t|--template]}} {{[-m|--match]}} "{{XPATH1}}" {{[-v|--value-of]}} "{{XPATH2}}" {{[-n|--nl]}} {{путь/к/вводу.xml|uri}}`

- Подсчитать элементы "XPATH1":

`xml {{[sel|select]}} {{[-t|--template]}} {{[-v|--value-of]}} "count({{XPATH1}})" {{путь/к/вводу.xml|uri}}`

- Подсчитать все узлы в одном или более XML-документах:

`xml {{[sel|select]}} {{[-T|--text]}} {{[-t|--template]}} {{[-f|--inp-name]}} {{[-o|--output]}} " " {{[-v|--value-of]}} "count(node())" {{[-n|--nl]}} {{путь/к/вводу1.xml|uri}} {{путь/к/вводу2.xml|uri}}`

- Показать справку:

`xml {{[sel|select]}} --help`
