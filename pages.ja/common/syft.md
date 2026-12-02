# syft

> コンテナイメージとファイルシステムからソフトウェア部品表（SBOM）を生成する。
> 詳細情報: <https://oss.anchore.com/docs/reference/syft/cli/>。

- コンテナイメージから SBOM を生成する:

`syft {{image:tag}}`

- ローカルディレクトリから SBOM を生成する:

`syft {{path/to/directory}}`

- コンテナアーカイブファイルから SBOM を生成する:

`syft {{path/to/archive.tar}}`

- SPDX JSON 形式で SBOM を生成する:

`syft {{image:tag}} {{[-o|--output]}} spdx-json`

- CycloneDX JSON 形式で SBOM を生成する:

`syft {{image:tag}} {{[-o|--output]}} cyclonedx-json`

- 特定の形式で SBOM をファイルに書き込む:

`syft {{image:tag}} {{[-o|--output]}} {{format}}={{path/to/output_file}}`

- ヘルプを表示する:

`syft {{[-h|--help]}}`

- バージョンを表示する:

`syft --version`
