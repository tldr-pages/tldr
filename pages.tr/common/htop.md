# htop

> Çalışan işlemler hakkında gerçek zamanlı ve dinamik bilgi göster.
> `top` komutunun geliştirilmiş bir sürümü.
> Ayrıca bakınız: `top`, `atop`, `glances`, `btop`, `btm`.
> Daha fazla bilgi için: <https://manned.org/htop>.

- Programı başlat:

`htop`

- Yalnızca belirli bir kullanıcıya ait işlemleri gösterecek şekilde başlat:

`htop {{[-u|--user]}} {{kullanıcı_adı}}`

- Üst-alt işlem ilişkilerini göstermek için işlemleri ağaç görünümünde hiyerarşik olarak göster:

`htop {{[-t|--tree]}}`

- İşlemleri belirtilen `sıralama_ölçütü`'ne göre sırala (kullanılabilir seçenekler için `htop --sort help` kullan):

`htop {{[-s|--sort]}} {{sıralama_ölçütü}}`

- Güncellemeler arasında saniyenin onda biri cinsinden belirtilen gecikmeyle başlat (ör. 50 = 5 saniye):

`htop {{[-d|--delay]}} {{50}}`

- Sistemi ve işlemleri değiştiren tüm özellikleri devre dışı bırak:

`htop --readonly`

- Program çalışırken etkileşimli komutları gör:

`{{<F1>|<?>}}`

- Başka bir sekmeye geç:

`<Tab>`
