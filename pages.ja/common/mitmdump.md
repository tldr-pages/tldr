# mitmdump

> HTTP トラフィックを表示、記録し、プログラムで変換する。
> mitmproxy のコマンドライン版。
> 詳細情報: <https://docs.mitmproxy.org/stable/#mitmdump>。

- プロキシを開始し、すべての出力をファイルに保存する:

`mitmdump {{[-w|--wfile]}} {{path/to/file}}`

- 保存したトラフィックファイルを POST リクエストだけにフィルタリングする:

`mitmdump {{[-nr|--no-server --read-flows]}} {{input_filename}} {{[-w|--wfile]}} {{output_filename}} "{{~m post}}"`

- 保存したトラフィックファイルを再生する:

`mitmdump {{[-nc|--no-server --client-replay]}} {{path/to/file}}`

- DNS トラフィックを傍受する（127.0.0.1:53 で傍受用 DNS サーバーを開始する）:

`sudo mitmdump {{[-m|--mode]}} dns`
