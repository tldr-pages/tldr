# sfc

> Windows システムファイルの整合性をスキャンする。
> 詳細情報: <https://learn.microsoft.com/windows-server/administration/windows-commands/sfc>。

- すべてのシステムファイルをスキャンし、可能であれば問題を修復する:

`sfc /scannow`

- 修復を試みずに、すべてのシステムファイルをスキャンする:

`sfc /verifyonly`

- 特定のファイルをスキャンし、可能であれば問題を修復する:

`sfc /scanfile={{path\to\file}}`

- 修復を試みずに、特定のファイルをスキャンする:

`sfc /verifyfile={{path\to\file}}`

- オフラインで修復するときに、ブートディレクトリを指定する:

`sfc /offbootdir={{path\to\directory}}`

- オフラインで修復するときに、Windows ディレクトリを指定する:

`sfc /offwindir={{path\to\directory}}`

- ヘルプを表示する:

`sfc`
