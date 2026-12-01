# micro

> モダンで直感的なターミナルベースのテキストエディタ。
> キーボードも使えるが、マウスでも移動やテキスト選択ができる。
> 詳細情報: <https://github.com/zyedidia/micro#usage>。

- ファイルを開く:

`micro {{path/to/file}}`

- ファイルを保存する:

`<Ctrl s>`

- 行全体を切り取る:

`<Ctrl k>`

- ファイル内のパターンを検索する（`<Ctrl n>`/`<Ctrl p>` を押すと次/前の一致へ移動）:

`<Ctrl f>{{pattern}}<Enter>`

- コマンドを実行する:

`<Ctrl e>{{command}}<Enter>`

- ファイル全体で置換を実行する:

`<Ctrl e>replaceall "{{pattern}}" "{{replacement}}"<Enter>`

- 終了する:

`<Ctrl q>`
