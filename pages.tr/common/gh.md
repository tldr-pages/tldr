# gh

> GitHub ile sorunsuz çalış.
> `config` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh>.

- Bir GitHub deposunu yerel olarak klonla:

`gh repo clone {{sahip}}/{{depo}}`

- Yeni bir issue oluştur:

`gh issue {{[new|create]}}`

- Geçerli deponun açık issue'larını görüntüle ve filtrele:

`gh issue {{[ls|list]}}`

- Bir issue'yu varsayılan web tarayıcısında görüntüle:

`gh issue view {{[-w|--web]}} {{issue_numarası|url}}`

- Bir pull request oluştur:

`gh pr {{[new|create]}}`

- Bir pull request'i varsayılan web tarayıcısında görüntüle:

`gh pr view {{[-w|--web]}} {{pr_numarası|url|dal}}`

- Belirli bir pull request'i yerel olarak checkout et:

`gh {{[co|pr checkout]}} {{pr_numarası|url|dal}}`

- Bir deponun pull request'lerinin durumunu kontrol et:

`gh pr status`
