# direnv

> 現在のディレクトリに応じて環境変数を読み込んだり解除したりするシェル拡張。
> 詳細情報: <https://github.com/direnv/direnv/blob/master/man/direnv.1.md>。

- 現在のディレクトリにある `.envrc` を読み込む許可を direnv に与える:

`direnv allow {{.}}`

- 現在のディレクトリにある `.envrc` を読み込む許可を取り消す:

`direnv deny {{.}}`

- デフォルトのテキストエディタで `.envrc` ファイルを編集し、終了時に環境を再読み込みする:

`direnv edit {{.}}`

- 環境の再読み込みをトリガーする:

`direnv reload`

- デバッグ用の状態情報を表示する:

`direnv status`
