# pmset

> システム環境設定 > 省エネルギーと同じように、macOS の電源管理設定を構成する。
> 設定を変更するコマンドは `sudo` で始める必要がある。
> 詳細情報: <https://keith.github.io/xcode-man-pages/pmset.1.html>。

- 現在の電源管理設定を表示する:

`pmset -g`

- 現在の電源とバッテリーレベルを表示する:

`pmset -g batt`

- ディスプレイを即座にスリープさせる:

`pmset displaysleepnow`

- 充電器接続時はディスプレイがスリープしないように設定する:

`sudo pmset -c displaysleep 0`

- バッテリー駆動時は15分後にディスプレイがスリープするように設定する:

`sudo pmset -b displaysleep 15`

- 平日の午前9時にコンピュータが自動で起動するようスケジュールする:

`sudo pmset repeat wake MTWRF 09:00:00`

- システムデフォルトに戻す:

`sudo pmset -a displaysleep 10 disksleep 10 sleep 30 womp 1`
