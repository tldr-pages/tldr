# defaults

> アプリケーションの macOS ユーザー設定を読み書きする。
> 詳細情報: <https://keith.github.io/xcode-man-pages/defaults.1.html>。

- アプリケーションオプションのシステムデフォルトを読み取る:

`defaults read "{{application}}" "{{option}}"`

- アプリケーションオプションのデフォルト値を読み取る:

`defaults read -app "{{application}}" "{{option}}"`

- ドメイン名、キー、値からキーワードを検索する:

`defaults find "{{keyword}}"`

- アプリケーションオプションのデフォルト値を書き込む:

`defaults write "{{application}}" "{{option}}" {{-type}} {{value}}`

- Mission Control のアニメーションを高速化する:

`defaults write com.apple.Dock expose-animation-duration -float 0.1`

- アプリケーションのすべてのデフォルトを削除する:

`defaults delete "{{application}}"`
