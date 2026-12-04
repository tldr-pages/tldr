# ping

> Ağdaki ana bilgisayarlara ICMP ECHO_REQUEST paketleri gönder.
> Daha fazla bilgi için: <https://keith.github.io/xcode-man-pages/ping.8.html>.

- Belirtilen ana bilgisayara ping at:

`ping "{{ana_bilgisayar_adı}}"`

- Bir ana bilgisayara belirli sayıda ping at:

`ping -c {{sayı}} "{{ana_bilgisayar}}"`

- İstekler arasındaki süreyi saniye olarak belirterek bir ana bilgisayara ping at (varsayılan 1 saniyedir):

`ping -i {{saniye}} "{{ana_bilgisayar}}"`

- Adresler için sembolik adları aramaya çalışmadan bir ana bilgisayara ping at:

`ping -n "{{ana_bilgisayar}}"`

- Bir ana bilgisayara ping at ve paket alındığında sesli uyarı ver (terminal destekliyorsa):

`ping -a "{{ana_bilgisayar}}"`

- Bir ana bilgisayara ping at ve her paketin alındığı zamanı yazdır (bu seçenek bir Apple eklemesidir):

`ping --apple-time "{{ana_bilgisayar}}"`
