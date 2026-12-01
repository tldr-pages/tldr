# rmlint

> ファイルシステム上の容量の無駄やその他の壊れたものを見つける。
> 詳細情報: <https://rmlint.readthedocs.io/en/latest/rmlint.1.html>。

- ディレクトリ内の重複、空、壊れたファイルをチェックする:

`rmlint {{path/to/directory1 path/to/directory2 ...}}`

- 特定のサイズより大きい重複をチェックし、タグ付きディレクトリ（ダブルスラッシュの後）内のファイルを優先的に保持する:

`rmlint {{[-s|--size]}} {{1MB}} {{path/to/directory}} // {{path/to/original_directory}}`

- 容量の無駄をチェックし、タグなしディレクトリ内のすべてを保持する:

`rmlint {{[-K|--keep-all-untagged]}} {{path/to/directory}} // {{path/to/original_directory}}`

- `rmlint` の実行で見つかった重複ファイルを削除する:

`./rmlint.sh`

- 名前を無視して、データに基づいて重複したディレクトリツリーを見つける:

`rmlint {{[-D|--merge-directories]}} {{path/to/directory}}`

- パスの深さ [d] が浅いファイルを原本としてマークし、同点の場合は長さ [l] が短い方を選ぶ:

`rmlint {{[-S|--rank-by]}} {{dl}} {{path/to/directory}}`

- ファイル名と内容が同一のファイルを見つけ、重複を削除するのではなくリンクする:

`rmlint {{[-c|--config]}} sh:link {{[-b|--match-basename]}} {{path/to/directory}}`

- `data` をマスターディレクトリとして使う。`data` にもあるバックアップ内の重複のみを見つける。`data` 内のファイルは削除しない:

`rmlint {{path/to/backup}} // {{path/to/data}} {{[-k|--keep-all-tagged]}} {{[-m|--must-match-tagged]}}`
