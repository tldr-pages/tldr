# fnm

> 高速な Node.js バージョンマネージャー。
> 詳細情報: <https://github.com/Schniz/fnm/blob/master/docs/commands.md>。

- 特定のバージョンの Node.js をインストールする:

`fnm {{[i|install]}} {{node_version}}`

- Node.js LTS をインストールする:

`fnm {{[i|install]}} --lts`

- 利用可能なすべての Node.js バージョンを一覧表示し、デフォルトを強調表示する:

`fnm {{[ls|list]}}`

- 現在のシェルで特定のバージョンの Node.js を使う:

`fnm use {{node_version}}`

- デフォルトの Node.js バージョンを設定する:

`fnm default {{node_version}}`

- 指定したバージョンの Node.js をアンインストールする:

`fnm {{[uni|uninstall]}} {{node_version}}`
