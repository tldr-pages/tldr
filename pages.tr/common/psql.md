# psql

> PostgreSQL istemcisi.
> Daha fazla bilgi için: <https://www.postgresql.org/docs/current/app-psql.html>.

- Veritabanına bağlan. Varsayılan olarak, oturum açmış kullanıcıyla 5432 portu üzerinden yerel sokete bağlanır:

`psql {{veritabanı}}`

- Belirtilen sunucuda, belirtilen portta çalışan veritabanına belirtilen kullanıcı adıyla, parola sorulmadan bağlan:

`psql {{[-h|--host]}} {{sunucu}} {{[-p|--port]}} {{port}} {{[-U|--username]}} {{kullanıcı_adı}} {{veritabanı}}`

- Veritabanına bağlan; kullanıcıdan parola istenir:

`psql {{[-h|--host]}} {{sunucu}} {{[-p|--port]}} {{port}} {{[-U|--username]}} {{kullanıcı_adı}} {{[-W|--password]}} {{veritabanı}}`

- Belirtilen veritabanında tek bir SQL sorgusu veya PostgreSQL komutu çalıştır (kabuk betiklerinde işe yarar):

`psql {{[-c|--command]}} '{{sorgu}}' {{veritabanı}}`

- Belirtilen veritabanında bir dosyadaki komutları çalıştır:

`psql {{veritabanı}} {{[-f|--file]}} {{yol/dosya.sql}}`
