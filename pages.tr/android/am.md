# am

> Android aktivite yöneticisi.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb#am>.

- Belirli bir bileşen ve paket adıyla ([n]ame) bir aktivite başlat:

`am start -n {{com.android.settings/.Settings}}`

- Bir intent eylemi ([a]ction) başlat ve ona veri ([d]ata) aktar:

`am start -a {{android.intent.action.VIEW}} -d {{tel:123}}`

- Belirli bir eylem ([a]ction) ve kategoriyle ([c]ategory) eşleşen bir aktivite başlat:

`am start -a {{android.intent.action.MAIN}} -c {{android.intent.category.HOME}}`

- Bir intent'i URI'ye dönüştür:

`am to-uri -a {{android.intent.action.VIEW}} -d {{tel:123}}`

- Bir öykünücüde veya cihazda ana ekran aktivitesini başlat:

`am start -W -c android.intent.category.HOME -a android.intent.action.MAIN`
