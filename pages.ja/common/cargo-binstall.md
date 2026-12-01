# cargo binstall

> CI アーティファクトから Rust バイナリをインストールする。
> バイナリが利用できない場合は `cargo install`（ソースコードから）にフォールバックする。
> 注意: これは Cargo の組み込みコマンドではないため、先にインストールする必要がある。
> 詳細情報: <https://github.com/cargo-bins/cargo-binstall>。

- <https://crates.io> からパッケージをインストールする:

`cargo binstall {{package}}`

- パッケージの特定のバージョンをインストールする（デフォルトは最新）:

`cargo binstall {{package}}@{{version}}`

- 確認プロンプトを無効にしてパッケージをインストールする:

`cargo binstall {{[-y|--no-confirm]}} {{package}}`
