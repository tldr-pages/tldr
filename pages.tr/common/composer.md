# composer

> PHP projeleri için paket tabanlı bir bağımlılık yöneticisi.
> Daha fazla bilgi için: <https://getcomposer.org/doc/03-cli.md>.

- Etkileşimli olarak bir `composer.json` dosyası oluştur:

`composer init`

- Bir paketi bu projeye bağımlılık olarak ekle ve `composer.json` dosyasına kaydet:

`composer require {{kullanıcı/paket}}`

- Bu projenin `composer.json` dosyasındaki tüm bağımlılıkları kur ve `composer.lock` dosyasını oluştur:

`composer install`

- Bir paketi bu projeden kaldır ve `composer.json` ile `composer.lock` dosyalarındaki bağımlılıklardan çıkar:

`composer remove {{kullanıcı/paket}}`

- Bu projenin `composer.json` dosyasındaki tüm bağımlılıkları güncelle ve yeni sürümleri `composer.lock` dosyasına yaz:

`composer update`

- Elle `composer.json` güncellemesi yaptıktan sonra yalnızca `composer.lock` dosyasını güncelle:

`composer update --lock`

- Bir bağımlılığın neden kurulamadığını öğren:

`composer why-not {{kullanıcı/paket}}`

- Composer'ı en son sürüme güncelle:

`composer self-update`
