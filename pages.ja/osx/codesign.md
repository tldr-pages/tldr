# codesign

> macOS のコード署名を作成し操作する。
> 詳細情報: <https://keith.github.io/xcode-man-pages/codesign.1.html>。

- 証明書でアプリケーションに署名する:

`codesign --sign "{{My Company Name}}" {{path/to/application_file.app}}`

- アプリケーションの証明書を検証する:

`codesign --verify {{path/to/application_file.app}}`
