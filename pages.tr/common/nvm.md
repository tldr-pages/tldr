# nvm

> Node.js sürümlerini kur, kaldır ya da sürümler arasında geçiş yap.
> "12.8" veya "v16.13.1" gibi sürüm numaralarını ve "node", "system" gibi etiketleri destekler.
> Ayrıca bakınız: `asdf`.
> Daha fazla bilgi için: <https://github.com/nvm-sh/nvm#usage>.

- Node.js'in belirli bir sürümünü kur/kaldır:

`nvm {{install|uninstall}} {{node_sürümü}}`

- Geçerli kabukta Node.js'in belirli bir sürümünü kullan:

`nvm use {{node_sürümü}}`

- Varsayılan Node.js sürümünü ayarla:

`nvm alias default {{node_sürümü}}`

- Kurulabilecek uzak sürümleri listele, yalnızca LTS (uzun süreli destek) sürümlerini göster:

`nvm ls-remote --lts`

- Kurulu sürümleri listele:

`nvm {{[ls|list]}}`

- Node.js'in belirli bir sürümünün REPL'ini başlat:

`nvm run {{node_sürümü}}`

- Bir betiği Node.js'in belirli bir sürümüyle çalıştır:

`nvm exec {{node_sürümü}} node {{yol/betik.js}}`

- Geçerli Node.js sürümünde çalışan en son npm sürümüne yükselt:

`nvm install-latest-npm`
