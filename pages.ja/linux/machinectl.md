# machinectl

> systemd マシンマネージャーを制御する。
> 仮想マシン、コンテナ、イメージに対する操作を実行する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/machinectl.html>。

- `systemd-nspawn` を使ってマシンをサービスとして開始する:

`sudo machinectl start {{machine_name}}`

- 実行中のマシンを停止する:

`sudo machinectl stop {{machine_name}}`

- 実行中のマシンの一覧を表示する:

`machinectl list`

- マシン内部で対話シェルを開く:

`sudo machinectl shell {{machine_name}}`
