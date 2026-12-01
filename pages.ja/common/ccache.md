# ccache

> C/C++ コンパイラキャッシュ。
> 注意: パッケージは通常 `/usr/lib/ccache/bin` にコンパイラへのシンボリックリンクを提供する。このディレクトリを `$PATH` の先頭に追加すると、それらに `ccache` が自動で使われる。
> 詳細情報: <https://ccache.dev/manual/latest.html>。

- 現在のキャッシュ統計を表示する:

`ccache {{[-s|--show-stats]}}`

- すべてのキャッシュをクリアする:

`ccache {{[-C|--clear]}}`

- 統計をリセットする（キャッシュ自体はリセットしない）:

`ccache {{[-z|--zero-stats]}}`

- C コードをコンパイルし、コンパイル出力をキャッシュする（すべての `gcc` 呼び出しで `ccache` を使うには上記の注意を参照）:

`ccache gcc {{path/to/file.c}}`
