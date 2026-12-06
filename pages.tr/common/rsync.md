# rsync

> Dosyaları uzak bir sunucuya ya da uzak bir sunucudan aktarır (iki uzak sunucu arasında değil); varsayılan olarak SSH kullanır.
> Uzak bir yol belirtmek için `user@host:path/to/file_or_directory` biçimini kullan.
> Daha fazla bilgi için: <https://download.samba.org/pub/rsync/rsync.1>.

- Bir dosya aktar (aktarımı denemek için `--dry-run` kullan):

`rsync {{yol/kaynak}} {{yol/hedef}}`

- Arşiv modunu kullan (dizinleri özyinelemeli kopyala, sembolik bağlantıları çözmeden kopyala; izinleri, sahipliği ve değiştirilme zamanlarını koru):

`rsync {{[-a|--archive]}} {{yol/kaynak}} {{yol/hedef}}`

- Veriyi hedefe gönderirken sıkıştır, ayrıntılı ve okunabilir bir ilerleme göster ve kesintiye uğrarsa kısmen aktarılmış dosyaları sakla:

`rsync {{[-zvhP|--compress --verbose --human-readable --partial --progress]}} {{yol/kaynak}} {{yol/hedef}}`

- Dizinleri özyinelemeli kopyala ve her dosyanın RAM'de kalmak yerine diske tamamen yazılmasını sağla:

`rsync {{[-r|--recursive]}} --fsync {{yol/kaynak}} {{yol/hedef}}`

- Dizinin içeriğini aktar, dizinin kendisini aktarma:

`rsync {{[-r|--recursive]}} {{yol/kaynak}}/ {{yol/hedef}}`

- Arşiv modunu kullan, sembolik bağlantıları çöz ve hedefte daha yeni olan dosyaları atla:

`rsync {{[-auL|--archive --update --copy-links]}} {{yol/kaynak}} {{yol/hedef}}`

- Bir dizini `rsyncd` çalıştıran uzak bir sunucudan aktar ve kaynakta olmayan dosyaları hedeften sil:

`rsync {{[-r|--recursive]}} --delete rsync://{{uzak_sunucu}}/{{yol/kaynak}} {{yol/hedef}}`

- Bir dosyayı varsayılandan (22) farklı bir port kullanarak SSH üzerinden aktar ve toplam ilerlemeyi göster:

`rsync {{[-e|--rsh]}} 'ssh -p {{port}}' --info progress2 {{uzak_sunucu}}:{{yol/kaynak}} {{yol/hedef}}`
