# sd

> 直感的な検索と置換。
> 詳細情報： <https://manned.org/sd>。

- `regex` を使って空白を取り除く（出力ストリーム： `stdout`）：

`{{echo 'lorem ipsum 23   '}} | sd '\s+$' ''`

- キャプチャグループを使って単語を置換する（出力ストリーム： `stdout`）：

`{{echo 'cargo +nightly watch'}} | sd '(\w+)\s+\+(\w+)\s+(\w+)' 'cmd: $1, channel: $2, subcmd: $3'`

- 特定のファイル内で検索と置換を行う（出力ストリーム： `stdout`）：

`sd {{[-p|--preview]}} '{{window.fetch}}' '{{fetch}}' {{path/to/file.js}}`

- 現在のプロジェクト内のすべてのファイルで検索と置換を行う：

`find . -type f -exec sd '{{from "react"}}' '{{from "preact"}}' {} \;`
