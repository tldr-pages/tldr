# nvm

> Node.js のバージョンをインストール、アンインストール、切り替えする。
> "12.8" や "v16.13.1" のようなバージョン番号と、"node" や "system" のようなラベルをサポートする。
> 参照: `asdf`。
> 詳細情報: <https://github.com/nvm-sh/nvm#usage>。

- 特定のバージョンの Node.js をインストール/アンインストールする:

`nvm {{install|uninstall}} {{node_version}}`

- 現在のシェルで特定のバージョンの Node.js を使う:

`nvm use {{node_version}}`

- デフォルトの Node.js バージョンを設定する:

`nvm alias default {{node_version}}`

- インストール可能なリモートバージョンを一覧表示し、LTS（長期サポート）バージョンのみ表示する:

`nvm ls-remote --lts`

- インストール済みのバージョンを一覧表示する:

`nvm {{[ls|list]}}`

- 特定のバージョンの Node.js の REPL を起動する:

`nvm run {{node_version}}`

- 特定のバージョンの Node.js でスクリプトを実行する:

`nvm exec {{node_version}} node {{path/to/script.js}}`

- 現在の Node.js バージョンで動作する最新の npm バージョンにアップグレードする:

`nvm install-latest-npm`
