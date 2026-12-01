# nodenv

> Node.js のバージョンを管理する。
> 詳細情報: <https://github.com/nodenv/nodenv>。

- 特定のバージョンの Node.js をインストールする:

`nodenv install {{version}}`

- 利用可能なバージョンの一覧を表示する:

`nodenv install --list`

- システム全体で特定のバージョンの Node.js を使う:

`nodenv global {{version}}`

- ディレクトリで特定のバージョンの Node.js を使う:

`nodenv local {{version}}`

- 現在のディレクトリの Node.js バージョンを表示する:

`nodenv version`

- Node.js でインストールされたコマンド（例: `npm`）の場所を表示する:

`nodenv which {{command}}`
