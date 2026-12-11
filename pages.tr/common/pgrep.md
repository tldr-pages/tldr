# pgrep

> Süreçleri adlarına göre bul.
> Daha fazla bilgi için: <https://keith.github.io/xcode-man-pages/pgrep.1.html>.

- Komut metni eşleşen çalışan tüm süreçlerin PID'lerini döndür:

`pgrep {{süreç_adı}}`

- PID'nin yanında süreç adını da yazdır ([l]ong output):

`pgrep -l {{süreç_adı}}`

- Süreçleri yalnızca süreç adına göre değil, tüm argüman listesine göre eşleştir ([f]ull):

`pgrep -f "{{süreç_adı}} {{parametre}}"`

- Her eşleşme için PID'yi tüm argüman listesiyle birlikte yazdır ([f]ull, [l]ist):

`pgrep -fl "{{süreç_adı}}"`

- Belirli bir kullanıcının (etkin UID) çalıştırdığı süreçleri ara ([u]ser):

`pgrep -u {{kullanıcı_adı}} {{süreç_adı}}`

- Eşleşen süreçlerden yalnızca en yenisini (en son başlatılanı) seç ([n]ewest):

`pgrep -n {{süreç_adı}}`
