# pytest

> Python のテストを実行する。
> 詳細情報: <https://docs.pytest.org/en/latest/how-to/usage.html>。

- 特定のファイルからテストを実行する:

`pytest {{path/to/test_file1.py path/to/test_file2.py ...}}`

- 特定のキーワード式に一致する名前のテストを実行する:

`pytest -k {{expression}}`

- テストが失敗するかエラーが発生したら直ちに終了する:

`pytest {{[-x|--exitfirst]}}`

- マーカーに一致する、またはマーカーを除外してテストを実行する:

`pytest -m {{marker_name1 and not marker_name2}}`

- 最後に失敗したテストから続けて、テストが失敗するまで実行する:

`pytest {{[--sw|--stepwise]}}`

- 出力をキャプチャせずにテストを実行する:

`pytest {{[-s|--capture=no]}}`

- 詳細度を上げて、個々のテスト名を表示しながらテストを実行する:

`pytest {{[-v|--verbose]}}`
