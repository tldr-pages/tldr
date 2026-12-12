# logcat

> Hata oluştuğunda alınan yığın izleri ve uygulama iletileri dahil sistem iletilerinin dökümünü al.
> Daha fazla bilgi için: <https://developer.android.com/tools/logcat>.

- Sistem kayıtlarını görüntüle:

`logcat`

- Sistem kayıtlarını bir dosyaya ([f]ile) yaz:

`logcat -f {{yol/dosya}}`

- Bir `regex` ile eşleşen satırları görüntüle:

`logcat --regex {{regex}}`

- Belirli bir PID'nin kayıtlarını görüntüle:

`logcat --pid {{süreç_kimliği}}`

- Belirli bir paketin işlemine ait kayıtları görüntüle:

`logcat --pid $(pidof -s {{paket}})`
