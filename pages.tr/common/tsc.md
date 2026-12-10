# tsc

> TypeScript derleyicisi.
> Daha fazla bilgi için: <https://www.typescriptlang.org/docs/handbook/compiler-options.html>.

- Bir TypeScript projesi başlat:

`tsc --init`

- Bir TypeScript dosyasını aynı adlı bir JavaScript dosyasına derle:

`tsc {{yol/dosya.ts}}`

- Bir TypeScript dosyasını belirli bir hedef sözdizimiyle JavaScript'e derle (varsayılan `ES3`):

`tsc {{[-t|--target]}} {{ES5|ES2015|ES2016|ES2017|ES2018|ESNEXT|...}} {{yol/dosya.ts}}`

- Bir TypeScript dosyasını özel adlı bir JavaScript dosyasına derle:

`tsc --outFile {{yol/çıktı_dosyası.js}} {{yol/girdi_dosyası.ts}}`

- Bir `tsconfig.json` dosyasında tanımlanan TypeScript projesinin tüm `.ts` dosyalarını derle (geçerli çalışma dizinindeki projeyi derlemek için `--build` yazılmayabilir):

`tsc {{[-b|--build]}} {{yol/tsconfig.json}}`

- Derleyiciyi bir metin dosyasından okunan komut satırı seçenekleri ve argümanlarıyla çalıştır:

`tsc @{{argümanlar.txt}}`

- Birden fazla JavaScript dosyasının tür denetimini yap ve yalnızca hataları göster:

`tsc --allowJs --checkJs --noEmit {{src/**/*.js}}`

- Derleyiciyi, kod değiştiğinde otomatik olarak yeniden derleyen izleme modunda çalıştır:

`tsc {{[-w|--watch]}}`
