# zoxide

> よく使うディレクトリを記録します。
> ランキングのアルゴリズムで最もよく一致するディレクトリに移動します。
> 詳細情報: <https://manned.org/zoxide>。

- 名前に `string` を含む最上位のディレクトリに移動する:

`zoxide query string`

- `string1`、次に `string2` を含む最上位のディレクトリに移動する:

`zoxide query string1 string2`

- 対話的にディレクトリを検索する (`fzf` が必要):

`zoxide query {{[-i|--interactive]}}`

- ディレクトリを追加するか、そのランクを上げる:

`zoxide add {{ディレクトリ/サブディレクトリ}}`

- `zoxide` のデータベースからディレクトリを削除する:

`zoxide remove {{ディレクトリ/サブディレクトリ}}`

- コマンドのエイリアス (`z`、`zi`) 用のシェル設定を生成する:

`zoxide init {{bash|elvish|fish|nushell|posix|powershell|tcsh|xonsh|zsh}}`
