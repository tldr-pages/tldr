# hexyl

> ターミナル用のシンプルな 16 進数ビューアー。色付き出力でバイトの種類を区別します。
> 参照: `od``, `xxd``, `hexdump`。
> 詳細情報: <https://github.com/sharkdp/hexyl/blob/master/doc/hexyl.1.md>。

- ファイルの 16 進数表現を表示する:

`hexyl {{path/to/file}}`

- ファイルの最初の n バイトの 16 進数表現を表示する:

`hexyl {{[-n|--length]}} {{n}} {{path/to/file}}`
