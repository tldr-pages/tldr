# adb

> Android Debug Bridge: bir Android emülatörüyle ya da bağlı Android cihazlarla iletişim kur.
> `shell` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb>.

- Sunucu sürecinin (adb server) çalışıp çalışmadığını denetle ve başlat:

`adb start-server`

- Sunucu sürecini (adb server) sonlandır:

`adb kill-server`

- Hedef emülatörde/cihazda uzak bir kabuk başlat:

`adb shell`

- Bir Android uygulamasını emülatöre/cihaza yükle:

`adb install -r {{yol/dosya}}.apk`

- Hedef cihazdan bir dosya/dizin kopyala:

`adb pull {{yol/cihazdaki_dosya_veya_dizin}} {{yol/yerel_hedef_dizin}}`

- Hedef cihaza bir dosya/dizin kopyala:

`adb push {{yol/yerel_dosya_veya_dizin}} {{yol/cihazdaki_hedef_dizin}}`

- Bağlı tüm cihazları listele:

`adb devices`

- Birden fazla cihaz varsa komutların hangi cihaza gönderileceğini belirt:

`adb -s {{cihaz_kimliği}} {{shell}}`
