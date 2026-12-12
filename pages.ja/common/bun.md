# bun

> JavaScript のランタイム兼ツールキット。
> バンドラー、テストランナー、パッケージマネージャを含みます。
> 詳細情報: <https://bun.com/docs>。

- カレントディレクトリに新しい Bun プロジェクトを作成する:

`bun init`

- JavaScript ファイルまたは `package.json` のスクリプトを実行する:

`bun run {{ディレクトリ/サブディレクトリ/ファイル|スクリプト名}}`

- ユニットテストを実行する:

`bun test`

- `package.json` に依存パッケージとして記載されているすべてのパッケージをダウンロードしてインストールする:

`bun {{[i|install]}}`

- `package.json` に依存パッケージを追加する:

`bun {{[a|add]}} {{パッケージ名}}`

- `package.json` から依存パッケージを削除する:

`bun {{[rm|remove]}} {{パッケージ名}}`

- REPL (対話型シェル) を起動する:

`bun repl`

- Bun を最新バージョンにアップグレードする:

`bun upgrade`
