# kernel-install

> `/boot` へカーネルと initrd イメージを追加し、そこから削除する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/kernel-install.html>。

- 設定済みまたは自動検出された現在のカーネル設定を表示する:

`kernel-install`

- 特定のカーネルイメージの設定を表示する:

`kernel-install inspect {{path/to/kernel_image}}`

- ブートローダーパーティションにカーネルを追加する:

`sudo kernel-install add {{kernel_version}} {{path/to/kernel_image}}`

- ブートローダーパーティションにカーネルと initramfs イメージを追加する:

`sudo kernel-install add {{kernel_version}} {{path/to/kernel_image}} {{path/to/initrd1 path/to/initrd2 ...}}`

- ブートローダーパーティションからカーネルを削除する:

`sudo kernel-install remove {{kernel_version}}`
