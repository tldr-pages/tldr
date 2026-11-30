# yq

> 軽量でポータブルな YAML プロセッサ。
> 詳細情報: <https://mikefarah.gitbook.io/yq/>。

- YAML ファイルを整形して出力する (v4以降):

`yq eval {{path/to/file.yaml}}`

- YAML ファイルを整形して出力する (v3):

`yq read {{path/to/file.yaml}} {{[-C|--colors]}}`

- 配列だけを含む YAML ファイルの最初の要素を出力する (v4以降):

`yq eval '.[0]' {{path/to/file.yaml}}`

- 配列だけを含む YAML ファイルの最初の要素を出力する (v3):

`yq read {{path/to/file.yaml}} '[0]'`

- ファイル内のキーに値を設定する (上書きする) (v4以降):

`yq eval '.{{key}} = "{{value}}"' {{[-i|--inplace]}} {{path/to/file.yaml}}`

- ファイル内のキーに値を設定する (上書きする) (v3):

`yq write {{[-i|--inplace]}} {{path/to/file.yaml}} '{{key}}' '{{value}}'`

- 2つのファイルをマージして `stdout` に出力する (v4以降):

`yq eval-all 'select(filename == "{{path/to/file1.yaml}}") * select(filename == "{{path/to/file2.yaml}}")' {{path/to/file1.yaml}} {{path/to/file2.yaml}}`

- 2つのファイルをマージして `stdout` に出力する (v3):

`yq merge {{path/to/file1.yaml}} {{path/to/file2.yaml}} {{[-C|--colors]}}`
