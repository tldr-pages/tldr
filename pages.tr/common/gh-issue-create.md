# gh issue create

> Bir depoda GitHub sorunları oluştur.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh_issue_create>.

- Mevcut depoda etkileşimli olarak yeni bir sorun oluştur:

`gh issue {{[new|create]}}`

- `bug` etiketiyle etkileşimli olarak yeni bir sorun oluştur:

`gh issue {{[new|create]}} {{[-l|--label]}} "bug"`

- Etkileşimli olarak yeni bir sorun oluştur ve belirtilen kullanıcılara ata:

`gh issue {{[new|create]}} {{[-a|--assignee]}} {{kullanıcı1,kullanıcı2,...}}`

- Başlık ve açıklamayla yeni bir sorun oluştur ve mevcut kullanıcıya ata:

`gh issue {{[new|create]}} {{[-t|--title]}} "{{başlık}}" {{[-b|--body]}} "{{açıklama}}" {{[-a|--assignee]}} "@me"`

- Etkileşimli olarak yeni bir sorun oluştur ve açıklama metnini bir dosyadan oku:

`gh issue {{[new|create]}} {{[-F|--body-file]}} {{yol/dosya}}`

- Varsayılan web tarayıcısında yeni bir sorun oluştur:

`gh issue {{[new|create]}} {{[-w|--web]}}`

- Yardımı görüntüle:

`gh issue {{[new|create]}} {{[-h|--help]}}`
