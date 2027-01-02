# adb

> Android Debug Bridge: bir Android emülatör örneği veya bağlı Android cihazlarla iletişim kur.
> `shell` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb>.

- adb sunucu sürecinin çalışıp çalışmadığını kontrol et ve başlat:

`adb start-server`

- adb sunucu sürecini sonlandır:

`adb kill-server`

- Hedef emülatör/cihaz örneğinde uzak bir shell başlat:

`adb shell`

- Bir Android uygulamasını emülatöre/cihaza yükle:

`adb install -r {{yol/dosya}}.apk`

- Hedef cihazdan bir dosya/dizin kopyala:

`adb pull {{yol/cihaz_dosya_veya_dizin}} {{yol/yerel_hedef_dizin}}`

- Hedef cihaza bir dosya/dizin kopyala:

`adb push {{yol/yerel_dosya_veya_dizin}} {{yol/cihaz_hedef_dizin}}`

- Bağlı tüm cihazları listele:

`adb devices`

- Birden fazla cihaz varsa komutların hangi cihaza gönderileceğini belirt:

`adb -s {{cihaz_kimliği}} {{komut}}`
