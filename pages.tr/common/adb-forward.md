# adb forward

> Soket bağlantılarını bağlı bir Android cihaza veya emülatöre yönlendir.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb>.

- Bir TCP portunu bağlı tek emülatöre veya cihaza yönlendir:

`adb forward tcp:{{yerel_port}} tcp:{{uzak_port}}`

- Bir TCP portunu belirli bir emülatöre veya cihaza yönlendir (cihaz kimliği / [s]eri numarası ile):

`adb -s {{cihaz_kimliği}} forward tcp:{{yerel_port}} tcp:{{uzak_port}}`

- Tüm yönlendirmeleri listele:

`adb forward --list`

- Bir yönlendirme kuralını kaldır:

`adb forward --remove tcp:{{yerel_port}}`

- Tüm yönlendirme kurallarını kaldır:

`adb forward --remove-all`
