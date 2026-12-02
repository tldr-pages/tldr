# grpcurl

> gRPC サーバーとやり取りする。
> `curl` の gRPC 版のようなもの。
> 詳細情報: <https://github.com/fullstorydev/grpcurl>。

- 空のリクエストを送信する:

`grpcurl {{grpc.server.com:443}} {{my.custom.server.Service/Method}}`

- ヘッダーとボディ付きのリクエストを送信する:

`grpcurl -H "{{Authorization: Bearer $token}}" -d '{{{"foo": "bar"}}}' {{grpc.server.com:443}} {{my.custom.server.Service/Method}}`

- サーバーが公開しているすべてのサービスを一覧表示する:

`grpcurl {{grpc.server.com:443}} list`

- 特定のサービスのすべてのメソッドを一覧表示する:

`grpcurl {{grpc.server.com:443}} list {{my.custom.server.Service}}`
