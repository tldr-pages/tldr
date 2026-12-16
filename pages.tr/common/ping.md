# ping

> Ağdaki ana bilgisayarlara ICMP ECHO_REQUEST paketleri gönder.
> Ayrıca bakınız: `mtr`.
> Daha fazla bilgi için: <https://manned.org/ping>.

- IP adresi `10.0.0.1` olan ana bilgisayara ping at (Not: `10.0.0.1`, `10.1` olarak kısaltılabilir):

`ping 10.0.0.1`

- Bir ana bilgisayara yalnızca belirtilen sayıda ping at:

`ping -c {{sayı}} {{ana_bilgisayar}}`

- İstekler arasındaki süreyi saniye cinsinden belirterek ana bilgisayara ping at (varsayılan 1 saniyedir):

`ping -i {{saniye}} {{ana_bilgisayar}}`

- Adreslerin sembolik adlarını çözümlemeye çalışmadan ana bilgisayara ping at:

`ping -n {{ana_bilgisayar}}`

- Ana bilgisayara ping at ve bir paket alındığında zil sesi çal (terminalin destekliyorsa):

`ping -a {{ana_bilgisayar}}`

- Yanıt alınamadığında da bir ileti görüntüle:

`ping -O {{ana_bilgisayar}}`

- Bir ana bilgisayara ping sayısını (`-c`), her paket için yanıt bekleme süresini (`-W`) ve tüm ping işleminin toplam süre sınırını (`-w`) belirterek ping at:

`ping -c {{sayı}} -W {{saniye}} -w {{saniye}} {{ana_bilgisayar}}`

- Yerel ağdaki tüm IPv6 ana bilgisayarlarına ping at:

`ping -6 ff02::1%{{eth0}}`
