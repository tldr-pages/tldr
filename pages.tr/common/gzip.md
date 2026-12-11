# gzip

> Dosyaları `gzip` sıkıştırmasıyla (LZ77) sıkıştır veya aç.
> Daha fazla bilgi için: <https://www.gnu.org/software/gzip/manual/gzip.html>.

- Bir dosyayı sıkıştır ve yerine bir `gzip` arşivi koy:

`gzip {{yol/dosya}}`

- Bir dosyayı aç ve yerine sıkıştırılmamış asıl hâlini koy:

`gzip {{[-d|--decompress]}} {{yol/dosya.gz}}`

- Sıkıştırılan her dosyanın adını ve küçülme yüzdesini göster:

`gzip {{[-v|--verbose]}} {{yol/dosya}}`

- Asıl dosyayı koruyarak bir dosyayı sıkıştır:

`gzip {{[-k|--keep]}} {{yol/dosya}}`

- Çıktı dosyasının adını belirterek bir dosyayı sıkıştır:

`gzip {{[-c|--stdout]}} {{yol/dosya}} >{{yol/sıkıştırılmış_dosya.gz}}`

- Çıktı dosyasının adını belirterek bir `gzip` arşivini aç:

`gzip {{[-cd|--stdout --decompress]}} {{yol/dosya.gz}} >{{yol/açılmış_dosya}}`

- Sıkıştırma düzeyini belirt. 1 en hızlı (düşük sıkıştırma), 9 en yavaş (yüksek sıkıştırma), varsayılan 6'dır:

`gzip -{{1..9}} {{[-c|--stdout]}} {{yol/dosya}} >{{yol/sıkıştırılmış_dosya.gz}}`

- Sıkıştırılmış bir dosyanın içeriğini listele:

`gzip {{[-l|--list]}} {{yol/dosya.txt.gz}}`
