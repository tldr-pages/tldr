# kubeseal

> Bitnami Sealed Secrets コントローラを使って Kubernetes シークレットを暗号化するクライアント側ユーティリティ。
> バージョン管理に安全に保存できる SealedSecret リソースを作成する。
> クラスターで実行中のコントローラが必要（例: `kubectl apply --filename controller.yaml` でインストール）。
> 詳細情報: <https://github.com/bitnami-labs/sealed-secrets>。

- YAML ファイルの Kubernetes シークレットを SealedSecret に暗号化する（デフォルトは JSON 出力）:

`kubeseal <{{secret.yaml}} >{{sealedsecret.json}}`

- API 認証にベアラートークンを使い、YAML または JSON 形式でシークレットを暗号化して出力する:

`kubeseal <{{secret.yaml}} {{[-o|--format]}} {{yaml|json}} --token {{my-bearer-token}} >{{sealedsecret.yaml}}`

- sealed-secrets コントローラの特定のコントローラ namespace と名前を使ってシークレットをシールする:

`kubeseal <{{secret.yaml}} --controller-namespace {{controller_namespace}} --controller-name {{controller_name}} >{{sealedsecret.yaml}}`

- 指定した名前とスコープで、ファイルから生のシークレット値を暗号化する:

`kubeseal --raw --from-file {{path/to/secret.txt}} --name {{my-secret}} --scope {{strict|namespace-wide|cluster-wide}} >{{sealedsecret.yaml}}`

- 基本認証でオフラインシーリング用にコントローラの公開証明書を取得する:

`kubeseal --fetch-cert --username {{username}} --password {{password}} >{{cert.pem}}`

- 取得した証明書を使ってオフラインでシークレットをシールする:

`kubeseal <{{secret.yaml}} --cert {{cert.pem}} >{{sealedsecret.yaml}}`

- 既存の SealedSecret ファイルにシークレットをその場でマージする:

`kubeseal <{{secret.yaml}} --merge-into {{sealedsecret.yaml}}`

- SealedSecret を適用せずに検証する:

`kubeseal <{{sealedsecret.yaml}} --validate`
