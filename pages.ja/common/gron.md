# gron

> `JSON` を個別の代入文に変換し、管理しやすくする。
> 詳細情報: <https://manned.org/gron>.

- `JSON` ファイルを個別の代入文に処理する:

`gron {{path/to/file|url}}`

- 出力データをソートしない:

`gron --no-sort {{path/to/file|url}}`

- 証明書の検証を無効にする:

`gron {{[-k|--insecure]}} {{url}}`

- `gron` の代入文の値を表示する:

`gron {{[-v|--values]}} {{path/to/file|url}}`

- `gron` で変換した代入文を `JSON` に戻す:

`gron {{[-u|--ungron]}} {{path/to/file|url}}`

- 入力の各行を個別の `JSON` オブジェクトとして処理する:

`gron {{[-s|--stream]}} {{path/to/file|url}}`

- 処理したデータを `JSON` ストリームとして表現する:

`gron {{[-j|--json]}} {{path/to/file|url}}`
