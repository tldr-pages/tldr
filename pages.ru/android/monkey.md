# monkey

> Запускать автоматизированные события на Android.
> Больше информации: <https://developer.android.google.cn/studio/test/other-testing-tools/monkey>.

- Запустить заданное количество случайных событий для приложения:

`monkey -p {{com.example.app}} {{количество_событий}}`

- Добавить задержку в 500 миллисекунд между событиями:

`monkey --throttle 500 -p {{com.example.app}} {{количество_событий}}`
