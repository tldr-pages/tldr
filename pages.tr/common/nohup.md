# nohup

> Terminal kapatıldığında bir sürecin çalışmaya devam etmesini sağla.
> Daha fazla bilgi için: <https://www.gnu.org/software/coreutils/manual/html_node/nohup-invocation.html>.

- Terminal kapandıktan sonra da çalışmaya devam edebilen bir süreç başlat:

`nohup {{komut}} {{argüman1 argüman2 ...}}`

- Komutu `nohup` ile arka planda başlat:

`nohup {{komut}} {{argüman1 argüman2 ...}} &`

- Terminal kapandıktan sonra da çalışmaya devam edebilen bir kabuk betiği çalıştır:

`nohup {{yol/betik.sh}} &`

- Bir süreç çalıştır ve çıktısını belirli bir dosyaya yaz:

`nohup {{komut}} {{argüman1 argüman2 ...}} >{{yol/çıktı_dosyası}} &`
