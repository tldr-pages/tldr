# vercel

> Vercel'e dağıtım yap ve dağıtımları yönet.
> Daha fazla bilgi için: <https://vercel.com/docs/cli>.

- Geçerli dizini dağıt:

`vercel`

- Geçerli dizini canlı ortama (production) dağıt:

`vercel --prod`

- Bir dizini dağıt:

`vercel {{yol/proje}}`

- Örnek bir proje başlat:

`vercel init`

- Ortam değişkenleriyle dağıt:

`vercel {{[-e|--env]}} {{ORTAM_DEĞİŞKENİ}}={{değer}}`

- Derleme sırasında kullanılacak ortam değişkenleriyle derle:

`vercel {{[-b|--build-env]}} {{ORTAM_DEĞİŞKENİ}}={{değer}}`

- Dağıtımın yapılacağı varsayılan bölgeleri ayarla:

`vercel --regions {{bölge_kimliği}}`

- Bir dağıtımı kaldır:

`vercel remove {{proje_adı}}`
