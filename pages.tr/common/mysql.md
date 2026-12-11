# mysql

> MySQL aracı.
> Daha fazla bilgi için: <https://manned.org/mysql>.

- Bir veritabanına bağlan:

`mysql {{veritabanı_adı}}`

- Bir veritabanına bağlan; kullanıcıdan parola istenir:

`mysql {{[-u|--user]}} {{kullanıcı}} {{[-p|--password]}} {{veritabanı_adı}}`

- Başka bir sunucudaki veritabanına bağlan:

`mysql {{[-h|--host]}} {{veritabanı_sunucusu}} {{veritabanı_adı}}`

- Bir Unix soketi üzerinden veritabanına bağlan:

`mysql {{[-S|--socket]}} {{yol/soket.sock}}`

- Bir betik dosyasındaki (toplu iş dosyası) SQL ifadelerini çalıştır:

`mysql {{[-e|--execute]}} "source {{dosya_adı.sql}}" {{veritabanı_adı}}`

- Bir veritabanını `mysqldump` ile oluşturulmuş bir yedekten geri yükle (kullanıcıdan parola istenir):

`mysql <{{yol/yedek.sql}} {{[-u|--user]}} {{kullanıcı}} {{[-p|--password]}} {{veritabanı_adı}}`

- Bir yedekten tüm veritabanlarını geri yükle (kullanıcıdan parola istenir):

`mysql <{{yol/yedek.sql}} {{[-u|--user]}} {{kullanıcı}} {{[-p|--password]}}`
