# traceroute

> Paketlerin bir ağ sunucusuna giderken izlediği yolu yazdır.
> Ayrıca bakınız: `mtr`.
> Daha fazla bilgi için: <https://manned.org/traceroute>.

- Bir sunucuya giden yolu izle:

`traceroute {{example.com}}`

- IP adreslerinin sunucu adlarına çevrilmesini kapat:

`traceroute -n {{example.com}}`

- Yanıt için bekleme süresini saniye cinsinden belirt:

`traceroute {{[-w|--wait]}} {{0.5}} {{example.com}}`

- Her atlama için gönderilecek sorgu sayısını belirt:

`traceroute {{[-q|--queries]}} {{5}} {{example.com}}`

- Yoklama paketinin boyutunu bayt cinsinden belirt:

`traceroute {{example.com}} {{42}}`

- Hedefe giden yoldaki MTU değerini belirle:

`traceroute --mtu {{example.com}}`

- Yolu izlemek için UDP yerine ICMP kullan:

`traceroute {{[-I|--icmp]}} {{example.com}}`
