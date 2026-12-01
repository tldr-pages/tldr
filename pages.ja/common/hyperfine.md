# hyperfine

> ベンチマークツール。
> 詳細情報: <https://manned.org/hyperfine>。

- 基本的なベンチマークを実行する（最低10回実行）:

`hyperfine '{{make}}'`

- 比較ベンチマークを実行する:

`hyperfine '{{make target1}}' '{{make target2}}'`

- ベンチマークの最小実行回数を変更する:

`hyperfine {{[-m|--min-runs]}} {{7}} '{{make}}'`

- ウォームアップ付きでベンチマークを実行する:

`hyperfine {{[-w|--warmup]}} {{5}} '{{make}}'`

- 各ベンチマーク実行前にコマンドを実行する（キャッシュのクリアなど）:

`hyperfine {{[-p|--prepare]}} '{{make clean}}' '{{make}}'`

- 実行ごとに1つのパラメータが変化するベンチマークを実行する:

`hyperfine {{[-p|--prepare]}} '{{make clean}}' {{[-P|--parameter-scan]}} {{num_threads}} {{1}} {{10}} '{{make --jobs {num_threads}}}'`
