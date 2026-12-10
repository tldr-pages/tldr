# pnpm

> Node.js için hızlı ve disk alanı açısından verimli paket yöneticisi.
> Node.js projelerini ve modül bağımlılıklarını yönet.
> Daha fazla bilgi için: <https://pnpm.io/pnpm-cli>.

- Bir `package.json` dosyası oluştur:

`pnpm init`

- Bağımlılık olarak `package.json` dosyasında listelenen tüm paketleri indir:

`pnpm {{[i|install]}}`

- Bir paketin belirli bir sürümünü indir ve `package.json` dosyasındaki bağımlılık listesine ekle:

`pnpm add {{modül_adı}}@{{sürüm}}`

- Bir paketi indir ve `package.json` dosyasındaki geliştirme bağımlılıkları listesine ekle:

`pnpm add {{modül_adı}} {{[-D|--save-dev]}}`

- Bir paketi indir ve global olarak kur:

`pnpm add {{modül_adı}} {{[-g|--global]}}`

- Bir paketi kaldır ve `package.json` dosyasındaki bağımlılık listesinden çıkar:

`pnpm {{[rm|remove]}} {{modül_adı}}`

- Yerel olarak kurulu modülleri ağaç şeklinde göster:

`pnpm {{[ls|list]}}`

- Global olarak kurulu üst düzey modülleri listele:

`pnpm {{[ls|list]}} {{[-g|--global]}} --depth {{0}}`
