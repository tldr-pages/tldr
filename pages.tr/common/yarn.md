# yarn

> Alternatif bir JavaScript ve Node.js paket yöneticisi.
> Daha fazla bilgi için: <https://yarnpkg.com/cli>.

- Bir modülü global olarak kur:

`yarn global add {{modül_adı}}`

- Bağımlılık olarak `package.json` dosyasında belirtilen tüm paketleri kur (`install` alt komutunu yazmak isteğe bağlıdır):

`yarn install`

- Bir modülü kur ve `package.json` dosyasına bağımlılık olarak kaydet (geliştirme bağımlılığı olarak kaydetmek için `--dev` ekle):

`yarn add {{modül_adı}}@{{sürüm}}`

- Bir modülü kaldır ve `package.json` dosyasından çıkar:

`yarn remove {{modül_adı}}`

- Etkileşimli olarak bir `package.json` dosyası oluştur:

`yarn init`

- Bir modülün neden bağımlılık olduğunu ve ona bağımlı olan diğer modülleri göster:

`yarn why {{modül_adı}}`
