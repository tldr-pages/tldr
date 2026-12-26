# duf

> Kullanılan ve boş disk alanını gösterir.
> Ayrıca bakınız: `ncdu`, `df`.
> Daha fazla bilgi için: <https://github.com/muesli/duf#usage>.

- Erişilebilen aygıtları listele:

`duf`

- Sanal, yinelenen veya erişilemeyen dosya sistemleri dahil her şeyi listele:

`duf --all`

- Yalnızca belirtilen aygıtları veya bağlama noktalarını göster:

`duf {{path/to/directory1 path/to/directory2 ...}}`

- Çıktıyı belirtilen disk kullanım ölçütüne göre sırala:

`duf --sort {{size|used|avail|usage}}`

- Belirli dosya sistemlerini göster veya gizle:

`duf --{{only-fs|hide-fs}} {{tmpfs|vfat|ext4|xfs}}`

- Çıktıyı seçilen alana göre sırala:

`duf --sort {{mountpoint|size|used|avail|usage|inodes|inodes_used|inodes_avail|inodes_usage|type|filesystem}}`

- `duf` doğru temayı seçemezse temayı değiştir:

`duf --theme {{dark|light}}`
