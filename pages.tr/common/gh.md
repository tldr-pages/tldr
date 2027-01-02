# gh

> GitHub ile sorunsuz çalış.
> `config` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh>.

- Bir GitHub deposunu yerel olarak klonla:

`gh repo clone {{sahip}}/{{depo}}`

- Yeni bir sorun oluştur:

`gh issue {{[new|create]}}`

- Mevcut deponun açık sorunlarını görüntüle ve filtrele:

`gh issue {{[ls|list]}}`

- Bir sorunu varsayılan web tarayıcısında görüntüle:

`gh issue view {{[-w|--web]}} {{sorun_numarası|url}}`

- Çekme isteği oluştur:

`gh pr {{[new|create]}}`

- Bir çekme isteğini varsayılan web tarayıcısında görüntüle:

`gh pr view {{[-w|--web]}} {{pr_numarası|url|dal}}`

- Belirli bir çekme isteğine yerelde geç:

`gh {{[co|pr checkout]}} {{pr_numarası|url|dal}}`

- Bir deponun çekme isteklerinin durumunu kontrol et:

`gh pr status`
