# yarn

> JavaScript と Node.js の代替パッケージマネージャ。
> 詳細情報: <https://yarnpkg.com/cli>。

- パッケージをグローバルにインストールする:

`yarn global add {{パッケージ名}}`

- `package.json` に記載されたすべての依存パッケージをインストールする (`install` は省略可能):

`yarn install`

- パッケージをインストールし、`package.json` の依存パッケージに保存する (開発用依存パッケージとして保存するには `--dev` を追加):

`yarn add {{パッケージ名}}@{{バージョン}}`

- パッケージをアンインストールし、`package.json` から削除する:

`yarn remove {{パッケージ名}}`

- 対話的に `package.json` ファイルを作成する:

`yarn init`

- パッケージが依存関係に含まれているかを調べ、それに依存している他のパッケージを一覧表示する:

`yarn why {{パッケージ名}}`
