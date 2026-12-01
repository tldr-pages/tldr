# hadolint

> Dockerfile リンター。
> 詳細情報: <https://github.com/hadolint/hadolint#cli>。

- Dockerfile をリントする:

`hadolint {{path/to/Dockerfile}}`

- 出力を JSON 形式で表示しながら Dockerfile をリントする:

`hadolint {{[-f|--format]}} {{json}} {{path/to/Dockerfile}}`

- 出力を特定の形式で表示しながら Dockerfile をリントする:

`hadolint {{[-f|--format]}} {{tty|json|checkstyle|codeclimate|codacy}} {{path/to/Dockerfile}}`

- 特定のルールを無視して Dockerfile をリントする:

`hadolint --ignore {{DL3006}} --ignore {{DL3008}} {{path/to/Dockerfile}}`

- 特定の信頼済みレジストリを使って複数の Dockerfile をリントする:

`hadolint --trusted-registry {{docker.io}} --trusted-registry {{example.com}}:{{5000}} {{path/to/Dockerfile1 path/to/Dockerfile2 ...}}`
