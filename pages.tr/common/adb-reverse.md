# adb reverse

> Bağlı bir Android cihazdan veya emülatörden ters soket bağlantılarını yönlendir.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb>.

- Emülatörlerden ve cihazlardan tüm ters soket bağlantılarını listele:

`adb reverse --list`

- Bağlı tek emülatörden veya cihazdan localhost'a bir TCP portunu yönlendir:

`adb reverse tcp:{{uzak_port}} tcp:{{yerel_port}}`

- Belirli bir emülatörden veya cihazdan (cihaz kimliği / [s]eri numarası ile) localhost'a bir TCP portunu yönlendir:

`adb -s {{cihaz_kimliği}} reverse tcp:{{uzak_port}} tcp:{{yerel_port}}`

- Bir emülatörden veya cihazdan ters soket bağlantısını kaldır:

`adb reverse --remove tcp:{{uzak_port}}`

- Tüm emülatörlerden ve cihazlardan tüm ters soket bağlantılarını kaldır:

`adb reverse --remove-all`
