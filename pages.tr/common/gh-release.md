# gh release

> GitHub sürümlerini yönet.
> Daha fazla bilgi için: <https://cli.github.com/manual/gh_release>.

- Bir GitHub deposundaki sürümleri, en fazla 30 öğeyle sınırlı olarak listele:

`gh release {{[ls|list]}}`

- Belirli bir sürüm hakkındaki bilgileri görüntüle:

`gh release view {{etiket}}`

- Yeni bir sürüm oluştur:

`gh release {{[new|create]}} {{etiket}}`

- Belirli bir sürümü sil:

`gh release delete {{etiket}}`

- Belirli bir sürümdeki dosyaları indir:

`gh release download {{etiket}}`

- Belirli bir sürüme dosya yükle:

`gh release upload {{etiket}} {{yol/dosya1 yol/dosya2 ...}}`
