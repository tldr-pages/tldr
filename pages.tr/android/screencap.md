# screencap

> Bir mobil ekranın ekran görüntüsünü al.
> Not: Bu komut sadece `adb shell` üzerinden kullanılabilir.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb#screencap>.

- Bir ekran görüntüsü al:

`screencap {{yol/dosya.png}}`

- Dosya içeriğini PNG olarak `stdout`'a yazdır:

`screencap -p`

- Bir ekran görüntüsü al ve bir `adb` bağlantısı üzerinden kaydet:

`adb shell screencap -p >{{yol/dosya.png}}`

- Yardımı görüntüle:

`screencap -h`
