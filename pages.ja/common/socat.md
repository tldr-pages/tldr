# socat

> 多目的リレー（SOcket CAT）。
> 詳細情報: <http://www.dest-unreach.org/socat/>。

- ポートで待ち受け、着信接続を待って、データを STDIO に転送する:

`sudo socat - TCP-LISTEN:8080,fork`

- SSL を使ってポートで待ち受け、`stdout` に出力する:

`sudo socat OPENSSL-LISTEN:4433,reuseaddr,cert=./cert.pem,cafile=./ca.cert.pem,key=./key.pem,verify=0 STDOUT`

- ホストとポートへの接続を作り、STDIO のデータを接続先ホストに転送する:

`sudo socat - TCP4:www.example.com:80`

- ローカルポートの着信データを別のホストとポートに転送する:

`sudo socat TCP-LISTEN:80,fork TCP4:www.example.com:80`

- マルチキャストルーティング方式でデータを送る:

`{{echo "Hello Multicast"}} | socat - UDP4-DATAGRAM:{{224.0.0.1}}:{{5000}}`

- マルチキャストからデータを受け取る:

`socat - UDP4-RECVFROM:{{5000}}`
