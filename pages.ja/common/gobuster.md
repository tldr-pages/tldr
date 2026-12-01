# gobuster

> Web サーバー上の隠しパスなどを総当たりで探す。
> 詳細情報: <https://github.com/OJ/gobuster#modes>.

- ワードリストに一致するディレクトリとファイルを発見する:

`gobuster dir {{[-u|--url]}} {{https://example.com/}} {{[-w|--wordlist]}} {{path/to/file}}`

- サブドメインを発見する:

`gobuster dns {{[-do|--domain]}} {{example.com}} {{[-w|--wordlist]}} {{path/to/file}}`

- Amazon S3 バケットを発見する:

`gobuster s3 {{[-w|--wordlist]}} {{path/to/file}}`

- サーバー上の他の仮想ホストを発見する:

`gobuster vhost {{[-u|--url]}} {{https://example.com/}} {{[-w|--wordlist]}} {{path/to/file}}`

- パラメーターの値をファジングする:

`gobuster fuzz {{[-u|--url]}} {{https://example.com/?parameter=FUZZ}} {{[-w|--wordlist]}} {{path/to/file}}`

- パラメーターの名前をファジングする:

`gobuster fuzz {{[-u|--url]}} {{https://example.com/?FUZZ=value}} {{[-w|--wordlist]}} {{path/to/file}}`
