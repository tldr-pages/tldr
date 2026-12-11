# gem

> Ruby programlama dili için bir paket yöneticisi.
> Daha fazla bilgi için: <https://guides.rubygems.org/command-reference/>.

- Uzak depoda gem ara ve mevcut tüm sürümleri göster:

`gem search {{normal_ifade}} {{[-a|--all]}}`

- Bir gem'in en son sürümünü kur:

`gem install {{gem_adı}}`

- Bir gem'in belirli bir sürümünü kur:

`gem install {{gem_adı}} {{[-v|--version]}} {{1.0.0}}`

- Bir gem'in eşleşen en son (SemVer) sürümünü kur:

`gem install {{gem_adı}} {{[-v|--version]}} '~> {{1.0}}'`

- Bir gem'i güncelle:

`gem update {{gem_adı}}`

- Tüm yerel gem'leri listele:

`gem list`

- Bir gem'i kaldır:

`gem uninstall {{gem_adı}}`

- Bir gem'in belirli bir sürümünü kaldır:

`gem uninstall {{gem_adı}} {{[-v|--version]}} {{1.0.0}}`
