# gh repo

> GitHub depolarıyla çalış.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh_repo>.

- Etkileşimli olarak yeni bir depo oluştur:

`gh repo {{[new|create]}}`

- Bir depoyu klonla:

`gh repo clone {{sahip}}/{{depo}}`

- Bir depoyu çatalla ve klonla:

`gh repo fork {{sahip}}/{{depo}} --clone`

- Bir depoyu varsayılan web tarayıcısında görüntüle:

`gh repo view {{depo}} {{[-w|--web]}}`

- Belirli bir kullanıcıya veya organizasyona ait depoları listele (sahip ayarlanmamışsa varsayılan sahip, şu anda oturum açmış kullanıcı olur):

`gh repo {{[ls|list]}} {{sahip}}`

- Yalnızca çatallanmamış depoları listele ve listelenecek depo sayısını sınırla (varsayılan: 30):

`gh repo {{[ls|list]}} {{sahip}} --source {{[-L|--limit]}} {{sınır}}`

- Belirli bir birincil kodlama diline sahip depoları listele:

`gh repo {{[ls|list]}} {{sahip}} {{[-l|--language]}} {{dil_adı}}`

- Mevcut yerel depoyu üst kaynağıyla senkronize et:

`gh repo sync`
