# gh pr create

> GitHub çekme isteklerini yönet.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh_pr_create>.

- Etkileşimli olarak bir çekme isteği oluştur:

`gh pr {{[new|create]}}`

- Mevcut dalın commit mesajlarından başlığı ve açıklamayı belirleyerek bir çekme isteği oluştur:

`gh pr {{[new|create]}} {{[-f|--fill]}}`

- Bir taslak çekme isteği oluştur:

`gh pr {{[new|create]}} {{[-d|--draft]}}`

- Taban dalı, başlığı ve açıklamayı belirterek bir çekme isteği oluştur:

`gh pr {{[new|create]}} {{[-B|--base]}} {{taban_dal}} {{[-t|--title]}} "{{başlık}}" {{[-b|--body]}} "{{açıklama}}"`

- Varsayılan web tarayıcısında bir çekme isteği açmaya başla:

`gh pr {{[new|create]}} {{[-w|--web]}}`
