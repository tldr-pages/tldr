# cosign

> OCI レジストリでのコンテナの署名、検証、保存。
> 詳細情報: <https://github.com/sigstore/cosign/blob/main/doc/cosign.md>。

- キーペアを生成する:

`cosign generate-key-pair`

- コンテナに署名し、署名をレジストリに保存する:

`cosign sign --key {{cosign.key}} {{image}}`

- Kubernetes シークレットに保存されたキーペアでコンテナイメージに署名する:

`cosign sign --key k8s://{{namespace}}/{{key}} {{image}}`

- ローカルのキーペアファイルで blob に署名する:

`cosign sign-blob --key {{cosign.key}} {{path/to/file}}`

- 公開鍵でコンテナを検証する:

`cosign verify --key {{cosign.pub}} {{image}}`

- Dockerfile 内の公開鍵でイメージを検証する:

`cosign dockerfile verify -key {{cosign.pub}} {{path/to/Dockerfile}}`

- Kubernetes シークレットに保存された公開鍵でイメージを検証する:

`cosign verify --key k8s://{{namespace}}/{{key}} {{image}}`

- コンテナイメージとその署名をコピーする:

`cosign copy {{example.com/src:latest}} {{example.com/dest:latest}}`
