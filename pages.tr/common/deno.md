# deno

> JavaScript, TypeScript ve WebAssembly için güvenli bir çalışma ortamı.
> `npm` veya `jsr` ile bağımlılık yönetimi ve bench, bundle, doc, coverage gibi araçlar içerir.
> Daha fazla bilgi için: <https://docs.deno.com/runtime/reference/cli/>.

- Bir REPL (etkileşimli kabuk, Read-Eval-Print Loop olarak da bilinir) başlat:

`deno`

- Sample adında yeni bir proje oluştur ve test et:

`deno init sample && cd sample && deno test`

- Bir dosyayı güvenli şekilde çalıştır. Gerekirse ağ, okuma vb. izinler için onay ister:

`deno run {{yol/dosya.ts}}`

- Bir dosyayı açık izinlerle ya da tüm izinleri vererek çalıştır (yalnızca kaynağa güveniyorsan):

`deno run {{--allow-env|--allow-net|--allow-write|--allow-all}} {{jsr:@deno/deployctl}}`

- Görevleri `deno.json` dosyasından, betikleri `package.json` dosyasından listele ve çalıştır:

`deno task`

- Bağımlılıkları `deno.json` veya `package.json` dosyasındaki (ve kilit dosyalarındaki) listeye göre kur:

`deno install`

- Tipleri denetle, kodu biçimlendir ve lint uygula (mümkünse düzelt):

`deno check && deno fmt && deno lint --fix`

- Betiği, içe aktarılan bağımlılıkları ve çalışma ortamını kendi başına çalışan tek bir yürütülebilir dosyada derle:

`deno compile {{yol/dosya.ts}}`
