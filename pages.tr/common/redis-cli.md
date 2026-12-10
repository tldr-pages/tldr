# redis-cli

> Bir Redis sunucusuyla bağlantı aç.
> Daha fazla bilgi için: <https://redis.io/docs/latest/develop/>.

- Yerel sunucuya bağlan:

`redis-cli`

- Uzak bir sunucuya varsayılan port (6379) üzerinden bağlan:

`redis-cli -h {{sunucu}}`

- Port numarası belirterek uzak bir sunucuya bağlan:

`redis-cli -h {{sunucu}} -p {{port}}`

- URI belirterek uzak bir sunucuya bağlan:

`redis-cli -u {{uri}}`

- Parola belirt:

`redis-cli -a {{parola}}`

- Bir Redis komutu çalıştır:

`redis-cli {{redis_komutu}}`

- Yerel kümeye bağlan:

`redis-cli -c`
