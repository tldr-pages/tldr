# systemd-analyze

> システムマネージャーを分析しデバッグする。
> ユニット（サービス、マウントポイント、デバイス、ソケット）のブートプロセスに関するタイミング詳細を表示する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html>。

- 最後のシステム起動時間を表示する:

`systemd-analyze`

- 初期化にかかった時間順に、実行中のすべてのユニットを一覧表示する:

`systemd-analyze blame`

- 起動時の時間的に重要なユニットのチェーンをツリーで表示する:

`systemd-analyze critical-chain`

- 各システムサービスがいつ開始したかを示す SVG ファイルを作成し、初期化にかかった時間を強調する:

`systemd-analyze plot >{{path/to/file.svg}}`

- 依存関係グラフを描画し、SVG ファイルに変換する:

`systemd-analyze dot | dot -T {{svg}} >{{path/to/file.svg}}`

- 実行中のユニットのセキュリティスコアを表示する:

`systemd-analyze security`

- コメントを表示せずに、すべての udev ルールをまとめて表示する:

`systemd-analyze cat-config udev/rules.d --tldr`
