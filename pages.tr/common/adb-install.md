# adb install

> Bağlı bir Android cihaza veya emülatöre paket yükle.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb>.

- Bir Android uygulamasını emülatöre/cihaza yükle:

`adb install {{yol/dosya}}.apk`

- Belirli bir emülatöre/cihaza bir Android uygulaması yükle (`$ANDROID_SERIAL` değişkenini geçersiz kılar):

`adb -s {{seri_numarası}} install {{yol/dosya}}.apk`

- Mevcut bir uygulamayı verilerini koruyarak yeniden yükle:

`adb install -r {{yol/dosya}}.apk`

- Sürüm kodu [d]üşürmeye izin vererek bir Android uygulaması yükle (yalnızca hata ayıklanabilir paketler):

`adb install -d {{yol/dosya}}.apk`

- Uygulama manifestinde listelenen tüm izinleri ver:

`adb install -g {{yol/dosya}}.apk`

- Yalnızca APK'nın değişen kısımlarını güncelleyerek yüklü bir paketi hızlıca güncelle:

`adb install --fastdeploy {{yol/dosya}}.apk`
