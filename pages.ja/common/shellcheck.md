# shellcheck

> シェルスクリプトのエラー、非推奨/安全でない機能の使用、悪い慣習を静的にチェックする。
> 詳細情報: <https://github.com/koalaman/shellcheck/wiki>。

- シェルスクリプトをチェックする:

`shellcheck {{path/to/script.sh}}`

- 指定したシェルの方言として解釈してシェルスクリプトをチェックする（スクリプト先頭の shebang を上書きする）:

`shellcheck {{[-s|--shell]}} {{sh|bash|dash|ksh}} {{path/to/script.sh}}`

- 1つ以上のエラータイプを無視する:

`shellcheck {{[-e|--exclude]}} {{SC1009,SC1073,...}} {{path/to/script.sh}}`

- source されるシェルスクリプトもチェックする:

`shellcheck {{[-a|--check-sourced]}} {{path/to/script.sh}}`

- 指定した形式で出力を表示する（デフォルトは `tty`）:

`shellcheck {{[-f|--format]}} {{tty|checkstyle|diff|gcc|json|json1|quiet}} {{path/to/script.sh}}`

- 1つ以上の任意（optional）チェックを有効にする:

`shellcheck {{[-o|--enable]}} {{add-default-case,avoid-nullary-conditions,...}} {{path/to/script.sh}}`

- デフォルトで無効な、利用可能なすべての任意チェックを一覧表示する:

`shellcheck --list-optional`

- 考慮する重大度のレベルを調整する（デフォルトは `style`）:

`shellcheck {{[-S|--severity]}} {{error|warning|info|style}} {{path/to/script.sh}}`
