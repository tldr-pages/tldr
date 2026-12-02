# mkcert

> ローカルで信頼される開発用証明書を作る。
> 詳細情報: <https://manned.org/mkcert>。

- ローカル CA をシステムの信頼ストアにインストールする:

`mkcert -install`

- 指定したドメインの証明書と秘密鍵を生成する:

`mkcert {{example.org}}`

- 複数のドメインの証明書と秘密鍵を生成する:

`mkcert {{example.org}} {{myapp.dev}} {{127.0.0.1}}`

- 指定したドメインとそのサブドメインのワイルドカード証明書と秘密鍵を生成する:

`mkcert "{{*.example.it}}"`

- ローカル CA をアンインストールする:

`mkcert -uninstall`
