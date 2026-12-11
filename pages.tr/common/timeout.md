# timeout

> Bir komutu zaman sınırıyla çalıştır.
> Daha fazla bilgi için: <https://www.gnu.org/software/coreutils/manual/html_node/timeout-invocation.html>.

- Bir `sleep 10` komutu çalıştır ve 3 saniye sonra sonlandır:

`timeout 3s sleep 10`

- Zaman sınırı dolunca komuta bir sinyal gönder (varsayılan `TERM`; tüm sinyalleri listelemek için `kill -l`):

`timeout {{[-s|--signal]}} {{INT|HUP|KILL|...}} {{5s}} {{sleep 10}}`

- Zaman aşımında gönderilen sinyali gösteren ayrıntılı çıktıyı `stderr`'e yaz:

`timeout {{[-v|--verbose]}} {{0.5s|1m|1h|1d|...}} {{komut}}`

- Zaman aşımı olsa da olmasa da komutun çıkış durumunu koru:

`timeout {{[-p|--preserve-status]}} {{1s|1m|1h|1d|...}} {{komut}}`

- Komut zaman aşımındaki ilk sinyali yok sayarsa belirli bir süre sonra zorlayıcı bir `KILL` sinyali gönder:

`timeout {{[-k|--kill-after]}} {{5m}} {{30s}} {{komut}}`
