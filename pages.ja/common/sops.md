# sops

> SOPS（Secrets OPerationS）: シークレットを管理するためのシンプルで柔軟なツール。
> 詳細情報: <https://github.com/getsops/sops>。

- ファイルを暗号化する:

`sops -e {{path/to/file.json}} >{{path/to/file.enc.json}}`

- ファイルを `stdout` に復号する:

`sops -d {{path/to/file.enc.json}}`

- `sops` ファイルで宣言されたキーを更新する:

`sops updatekeys {{path/to/file.enc.yaml}}`

- `sops` ファイルのデータキーをローテーションする:

`sops -r {{path/to/file.enc.yaml}}`

- 暗号化されたファイルの拡張子を変更する:

`sops -d --input-type json {{path/to/file.enc.json}}`

- キーは名前で、配列要素は番号で指定して抽出する:

`sops -d --extract '["an_array"][1]' {{path/to/file.enc.json}}`

- 2つの `sops` ファイルの差分を表示する:

`diff <(sops -d {{path/to/secret1.enc.yaml}}) <(sops -d {{path/to/secret2.enc.yaml}})`
