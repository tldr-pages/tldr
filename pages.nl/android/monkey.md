# monkey

> Voer geautomatiseerde events uit op een Android-apparaat.
> Meer informatie: <https://developer.android.google.cn/studio/test/other-testing-tools/monkey>.

- Voer een vast aantal willekeurige events uit op een app:

`monkey -p {{com.example.app}} {{aantal_events}}`

- Voeg een vertraging van 500 milliseconden toe tussen events:

`monkey --throttle 500 -p {{com.example.app}} {{aantal_events}}`
