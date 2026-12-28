# gh auth

> Bir GitHub sunucusunda kimlik doğrula.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh_auth>.

- Etkileşimli istem ile oturum aç:

`gh auth login`

- `stdin`'den alınan bir token ile oturum aç (<https://github.com/settings/tokens> adresinde oluşturulur):

`echo {{token}} | gh auth login --with-token`

- Oturum açıp açmadığını kontrol et:

`gh auth status`

- Oturumu kapat:

`gh auth logout`

- Belirli bir GitHub Enterprise Sunucusu ile oturum aç:

`gh auth login {{[-h|--hostname]}} {{github.example.com}}`

- Önceden eklenen kapsamları koruyarak saklanan kimlik bilgilerini yenile:

`gh auth refresh`

- İzin kapsamlarını genişlet:

`gh auth refresh {{[-s|--scopes]}} {{repo,admin:repo_hook,admin:org,admin:public_key,admin:org_hook,...}}`
