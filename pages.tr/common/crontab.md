# crontab

> Geçerli kullanıcı için belirli zaman aralıklarında çalışacak cron görevleri planla.
> Daha fazla bilgi için: <https://manned.org/crontab>.

- Geçerli kullanıcının crontab dosyasını düz[e]nle:

`crontab -e`

- Belirli bir kullanıcının ([u]ser) crontab dosyasını düz[e]nle:

`sudo crontab -e -u {{kullanıcı}}`

- Geçerli crontab'ı verilen dosyanın içeriğiyle değiştir:

`crontab {{yol/dosya}}`

- Geçerli kullanıcının mevcut cron görevlerini [l]istele:

`crontab -l`

- Geçerli kullanıcının tüm cron görevlerini kaldır ([r]emove):

`crontab -r`

- Her gün saat 10:00'da çalışan örnek cron görevi (* herhangi bir değer anlamına gelir):

`0 10 * * * {{çalıştırılacak_komut}}`

- Her 10 dakikada bir bir komut çalıştıran örnek cron görevi:

`*/10 * * * * {{çalıştırılacak_komut}}`

- Her cuma saat 02:30'da belirli bir betiği çalıştıran örnek cron görevi:

`30 2 * * Fri /{{yol/betik.sh}}`
