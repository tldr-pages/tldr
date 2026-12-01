# plutil

> プロパティリスト（"plist"）ファイルを表示、変換、検証、編集する。
> 詳細情報: <https://keith.github.io/xcode-man-pages/plutil.1.html>。

- 1つ以上の plist ファイルの内容を人間可読形式で表示する:

`plutil -p {{file1.plist file2.plist ...}}`

- 1つ以上の plist ファイルを XML 形式に変換し、元のファイルをその場で上書きする:

`plutil -convert xml1 {{file1.plist file2.plist ...}}`

- 1つ以上の plist ファイルをバイナリ形式に変換し、元のファイルをその場で上書きする:

`plutil -convert binary1 {{file1.plist file2.plist ...}}`

- plist ファイルを別の形式に変換し、新しいファイルに書き出す:

`plutil -convert {{xml1|binary1|json|swift|objc}} {{path/to/file.plist}} -o {{path/to/new_file.plist}}`

- plist ファイルを別の形式に変換し、`stdout` に書き出す:

`plutil -convert {{xml1|binary1|json|swift|objc}} {{path/to/file.plist}} -o -`
