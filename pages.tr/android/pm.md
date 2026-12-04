# pm

> Android Paket Yöneticisi aracı.
> Daha fazla bilgi için: <https://developer.android.com/tools/adb#pm>.

- Kurulu paketleri listele:

`pm list packages`

- Belirtilen yoldan bir uygulama paketi kur:

`pm install /{{yol/uygulama}}.apk`

- Bir paketi cihazdan kaldır:

`pm uninstall {{paket}}`

- Bir paketin tüm uygulama verilerini temizle:

`pm clear {{paket}}`

- Bir paketi veya bileşeni etkinleştir:

`pm enable {{paket_veya_sınıf}}`

- Bir paketi veya bileşeni devre dışı bırak:

`pm disable-user {{paket_veya_sınıf}}`

- Bir uygulamaya bir izin ver:

`pm grant {{paket}} {{android.permission.CAMERA|android.permission.ACCESS_FINE_LOCATION|android.permission.READ_CONTACTS|...}}`

- Bir uygulamanın bir iznini geri al:

`pm revoke {{paket}} {{android.permission.CAMERA|android.permission.ACCESS_FINE_LOCATION|android.permission.READ_CONTACTS|...}}`
