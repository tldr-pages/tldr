# compact

> NTFS パーティション上のファイルやディレクトリの圧縮状態を表示または変更する。
> 詳細情報: <https://learn.microsoft.com/windows-server/administration/windows-commands/compact>。

- 現在のディレクトリ内のファイルの圧縮状態を表示する:

`compact`

- 特定のファイルを圧縮する:

`compact /c {{path\to\file}}`

- 特定のファイルを解凍する:

`compact /u {{path\to\file}}`

- ディレクトリとそのサブディレクトリ内のすべてのファイルを圧縮する:

`compact /c /s {{path\to\directory}}`

- ディレクトリとそのサブディレクトリ内のすべてのファイルを解凍する:

`compact /u /s {{path\to\directory}}`
