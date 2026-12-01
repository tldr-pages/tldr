# bootctl

> EFI ファームウェアのブート設定を制御し、ブートローダーを管理する。
> 参照: `kernel-install`。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/bootctl.html>。

- システムファームウェアとブートローダーに関する情報を表示する:

`bootctl`

- 利用可能なすべてのブートローダーエントリを表示する:

`bootctl list`

- ブートエントリをデフォルトのブート先に設定する:

`sudo bootctl set-default {{entry_id}}`

- 次回ブート時にシステムファームウェアに入るフラグを設定する（`sudo systemctl reboot --firmware-setup` と同様）:

`sudo bootctl reboot-to-firmware true`

- EFI システムパーティションへのパスを指定する（デフォルトは `/efi/`、`/boot/`、`/boot/efi`）:

`bootctl --esp-path /{{path/to/efi_system_partition}}/`

- EFI システムパーティションに `systemd-boot` をインストールする:

`sudo bootctl install`

- EFI システムパーティションからインストール済みの `systemd-boot` のすべてのバージョンを削除する:

`sudo bootctl remove`
