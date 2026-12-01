# feroxbuster

> Rust で書かれた、シンプルで高速な再帰的コンテンツ発見ツール。
> Web サーバー上の隠しパスなどを総当たりで探すのに使う。
> 詳細情報: <https://epi052.github.io/feroxbuster-docs/configuration/command-line>。

- 拡張子と100スレッドとランダムなユーザーエージェントで、ワードリストに一致する特定のディレクトリとファイルを発見する:

`feroxbuster --url "{{https://example.com}}" --wordlist {{path/to/file}} --threads 100 --extensions "{{php,txt}}" --random-agent`

- 特定のプロキシ経由で、再帰なしにディレクトリを列挙する:

`feroxbuster --url "{{https://example.com}}" --wordlist {{path/to/file}} --no-recursion --proxy "{{http://127.0.0.1:8080}}"`

- Web ページ内のリンクを見つける:

`feroxbuster --url "{{https://example.com}}" --extract-links`

- 特定のステータスコードと文字数でフィルタリングする:

`feroxbuster --url "{{https://example.com}}" --filter-status {{301}} --filter-size {{4092}}`
