# adb connect

> Bir Android cihaza kablosuz olarak bağlan.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb>.

- Bir Android cihazla eşleştir (adres ve eşleştirme kodu geliştirici seçeneklerinde bulunabilir):

`adb pair {{ip_adresi}}:{{port}}`

- Bir Android cihaza bağlan (port eşleştirmedekinden farklı olacaktır):

`adb connect {{ip_adresi}}:{{port}}`

- Bir cihazın bağlantısını kes:

`adb disconnect {{ip_adresi}}:{{port}}`
