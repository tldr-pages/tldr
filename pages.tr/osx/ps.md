# ps

> Çalışan süreçler hakkında bilgi.
> Daha fazla bilgi için: <https://keith.github.io/xcode-man-pages/ps.1.html>.

- Çalışan tüm süreçleri listele:

`ps aux`

- Çalışan tüm süreçleri komut dizgisinin tamamıyla birlikte listele:

`ps auxww`

- Bir dizgiyle eşleşen bir süreci ara:

`ps aux | grep {{dizgi}}`

- Bir sürecin üst süreç kimliğini (PPID) al:

`ps -o ppid= -p {{süreç_kimliği}}`

- Süreçleri bellek tüketimine göre sırala:

`ps -m`

- Süreçleri CPU tüketimine göre sırala:

`ps -r`
