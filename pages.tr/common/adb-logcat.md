# adb logcat

> Sistem mesajlarının günlüğünü dök.
> Daha fazla bilgi için: <https://developer.android.com/tools/logcat>.

- Sistem günlüklerini görüntüle:

`adb logcat`

- Bir `reg[e]x` ile eşleşen satırları görüntüle:

`adb logcat -e {{düzenli_ifade}}`

- Belirli bir modda ([V]erbose, [D]ebug, [I]nfo, [W]arning, [E]rror, [F]atal, [S]ilent) bir etiketin günlüklerini görüntüle, diğer etiketleri filtrele:

`adb logcat {{etiket}}:{{mod}} *:S`

- React Native uygulamalarının günlüklerini [V]erbose modunda görüntüle, diğer etiketleri [S]essiz bırak:

`adb logcat ReactNative:V ReactNativeJS:V *:S`

- Öncelik düzeyi [W]arning ve üzeri olan tüm etiketlerin günlüklerini görüntüle:

`adb logcat *:W`

- Belirli bir PID'nin günlüklerini görüntüle:

`adb logcat --pid {{süreç_kimliği}}`

- Belirli bir paketin sürecinin günlüklerini görüntüle:

`adb logcat --pid $(adb shell pidof -s {{paket}})`

- Günlüğü renklendir (genellikle filtrelerle birlikte kullanılır):

`adb logcat -v color`
