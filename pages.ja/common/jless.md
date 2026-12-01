# jless

> JSON データを対話的に表示し探索する。
> 参照: `jq`, `fx`, `less`。
> 詳細情報: <https://jless.io/user-guide>。

- JSON ファイルを開く:

`jless {{path/to/file.json}}`

- `stdin` から JSON を読み取る:

`cat {{path/to/file.json}} | jless`

- ファイル拡張子に関係なく YAML パースを強制する:

`jless --yaml {{path/to/file}}`

- ラインモードで開始する（波括弧、カンマ、引用されたオブジェクトキーを表示する）:

`jless {{[-m|--mode]}} line {{path/to/file.json}}`

- 行番号を隠す:

`jless {{[-N|--no-line-numbers]}} {{path/to/file.json}}`

- 相対行番号を表示する:

`jless {{[-r|--relative-line-numbers]}} {{path/to/file.json}}`

- [対話] パターンを前方検索する（次の/前のマッチには `<n>`/`<N>` を押す）:

`</>{{pattern}}`

- [対話] 終了する:

`<q>`
