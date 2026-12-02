# age

> シンプルでモダンで安全なファイル暗号化ツール。
> 参照: `age-keygen`, `age-inspect`。
> 詳細情報: <https://github.com/FiloSottile/age#usage>。

- パスフレーズで復号できる暗号化ファイルを生成する:

`age {{[-p|--passphrase]}} {{[-o|--output]}} {{path/to/encrypted_file.age}} {{path/to/unencrypted_file}}`

- リテラルとして入力した1つ以上の公開鍵でファイルを暗号化する（`--recipient` フラグを繰り返して複数の公開鍵を指定する）:

`age {{[-r|--recipient]}} {{public_key}} {{[-o|--output]}} {{path/to/encrypted_file.age}} {{path/to/unencrypted_file}}`

- ファイルに書かれた公開鍵（1行に1つ）で1人以上の受信者向けにファイルを暗号化する:

`age {{[-R|--recipients-file]}} {{path/to/recipients_file.txt}} {{[-o|--output]}} {{path/to/encrypted_file.age}} {{path/to/unencrypted_file}}`

- パスフレーズでファイルを復号する:

`age {{[-d|--decrypt]}} {{[-o|--output]}} {{path/to/decrypted_file}} {{path/to/encrypted_file.age}}`

- 秘密鍵ファイルでファイルを復号する:

`age {{[-d|--decrypt]}} {{[-i|--identity]}} {{path/to/private_key_file}} {{[-o|--output]}} {{path/to/decrypted_file}} {{path/to/encrypted_file.age}}`
