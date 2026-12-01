# nvme

> NVMe ストレージのユーザースペースユーティリティ。
> 詳細情報: <https://manned.org/nvme>。

- すべての NVMe デバイスを一覧表示する:

`sudo nvme list`

- デバイス情報を表示する:

`sudo nvme smart-log {{device}}`

- NVMe デバイス上のユーザーデータを安全に消去する:

`sudo nvme format {{[-s|--ses]}} 1 {{[-r|--reset]}} {{device}}`
