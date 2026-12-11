# pm2

> Node.js için süreç yöneticisi.
> Günlük yönetimi, izleme ve süreçleri yapılandırmak için kullanılır.
> Daha fazla bilgi için: <https://pm2.keymetrics.io/docs/usage/quick-start/>.

- Bir süreci, sonraki işlemlerde kullanılabilecek bir adla başlat:

`pm2 start {{app.js}} --name {{uygulama_adı}}`

- Süreçleri listele:

`pm2 list`

- Tüm süreçleri izle:

`pm2 monit`

- Bir süreci durdur:

`pm2 stop {{uygulama_adı}}`

- Bir süreci yeniden başlat:

`pm2 restart {{uygulama_adı}}`

- Tüm süreçleri daha sonra yeniden canlandırmak üzere kaydet:

`pm2 save`

- Daha önce kaydedilen süreçleri yeniden canlandır:

`pm2 resurrect`
