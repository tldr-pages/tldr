# php

> PHP komut satırı arayüzü.
> Daha fazla bilgi için: <https://www.php.net/manual/en/features.commandline.options.php>.

- Bir PHP betiğini ayrıştır ve çalıştır:

`php {{yol/dosya}}`

- Bir PHP betiğinin sözdizimini denetle ([l]int):

`php {{[-l|--syntax-check]}} {{yol/dosya}}`

- PHP'yi etkileşimli olarak çalıştır (inter[a]ctive):

`php {{[-a|--interactive]}}`

- PHP kodu çalıştır (Not: `<? ?>` etiketlerini kullanma; çift tırnakları ters eğik çizgiyle kaçır):

`php {{[-r|--run]}} "{{kod}}"`

- Geçerli dizinde PHP'nin yerleşik web sunucusunu başlat:

`php {{[-S|--server]}} {{sunucu}}:{{port}}`

- Kurulu PHP eklentilerini listele:

`php {{[-m|--modules]}}`

- Geçerli PHP yapılandırması hakkındaki bilgileri göster:

`php {{[-i|--info]}}`

- Belirli bir fonksiyon hakkındaki bilgileri göster:

`php {{[--rf|--rfunction]}} {{fonksiyon_adı}}`
