# vault

> HashiCorp Vault とやり取りする。
> 詳細情報: <https://developer.hashicorp.com/vault/docs/commands>。

- Vault サーバーに接続し、新しい暗号化データストアを初期化する:

`vault init`

- 暗号化データストアにアクセスするために必要なキーシェアの1つを提供して、vault を開封（ロック解除）する:

`vault unseal {{key-share-x}}`

- 認証トークンを使って、Vault サーバーに対して CLI クライアントを認証する:

`vault auth {{authentication_token}}`

- "secret" と呼ばれる汎用バックエンドを使って、新しいシークレットを vault に保存する:

`vault write secret/{{hello}} value={{world}}`

- "secret" と呼ばれる汎用バックエンドを使って、vault から値を読み取る:

`vault read secret/{{hello}}`

- 値から特定のフィールドを読み取る:

`vault read -field={{field_name}} secret/{{hello}}`

- データストアの暗号化キーをメモリから削除して、Vault サーバーを封印（ロック）する:

`vault seal`
