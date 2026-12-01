# hostnamectl

> コンピュータのホスト名を取得または設定する。
> 詳細情報: <https://www.freedesktop.org/software/systemd/man/latest/hostnamectl.html>。

- コンピュータのホスト名を取得する:

`hostnamectl`

- コンピュータのホスト名を設定する:

`sudo hostnamectl set-hostname "{{hostname}}"`

- コンピュータの pretty なホスト名を設定する:

`sudo hostnamectl set-hostname --static "{{hostname.example.com}}" && sudo hostnamectl set-hostname --pretty "{{hostname}}"`

- ホスト名をデフォルト値にリセットする:

`sudo hostnamectl set-hostname --pretty ""`
