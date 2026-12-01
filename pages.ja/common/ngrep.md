# ngrep

> `regex` を使ってネットワークトラフィックのパケットをフィルタリングする。
> 詳細情報: <https://github.com/jpr5/ngrep/blob/master/EXAMPLES.md>。

- すべてのインターフェースのトラフィックをキャプチャする:

`ngrep -d any`

- 特定のインターフェースのトラフィックをキャプチャする:

`ngrep -d {{eth0}}`

- インターフェース eth0 のポート22を横切るトラフィックをキャプチャする:

`ngrep -d {{eth0}} port 22`

- ホストとの間のトラフィックをキャプチャする:

`ngrep host {{www.example.com}}`

- インターフェース eth0 のキーワード 'User-Agent:' をフィルタリングする:

`ngrep -d eth0 'User-Agent:'`
