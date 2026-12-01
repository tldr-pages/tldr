# jello

> Python 構文を使う JSON プロセッサ。
> 詳細情報: <https://github.com/kellyjonbrazil/jello#usage>。

- `stdin` から `stdout` へ JSON または JSON-Lines データを整形表示する:

`cat {{file.json}} | jello`

- `stdin` から `stdout` へ JSON または JSON Lines データのスキーマを出力する（grep に便利）:

`cat {{file.json}} | jello -s`

- `stdin` から `stdout` へ JSON または JSON-Lines データの配列のすべての要素（またはオブジェクトのすべての値）を出力する:

`cat {{file.json}} | jello -l`

- `stdin` から `stdout` へ JSON または JSON-Lines データの最初の要素を出力する:

`cat {{file.json}} | jello _[0]`

- `stdin` から `stdout` へ、各要素の指定したキーの値を出力する:

`cat {{file.json}} | jello '[i.{{key_name}} for i in _]'`

- 複数のキーの値を新しい JSON オブジェクトとして出力する（入力 JSON に `key_name1` と `key_name2` のキーがあると仮定）:

`cat {{file.json}} | jello '{{{"key1": _.key_name1, "key2": _.key_name2, ...}}}'`

- 指定したキーの値を文字列として出力する（JSON 出力を無効化する）:

`cat {{file.json}} | jello -r '"{{some text}}: " + _.{{key_name}}'`
