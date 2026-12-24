# tsc

> TypeScript derleyicisi.
> Daha fazla bilgi için: <https://www.typescriptlang.org/docs/handbook/compiler-options.html>.

- Bir TypeScript projesi başlat:

`tsc --init`

- Bir TypeScript dosyasını aynı ada sahip bir JavaScript dosyasına derle:

`tsc {{yol/dosya.ts}}`

- Bir TypeScript dosyasını belirli bir hedef söz dizimini kullanarak JavaScript'e derle (varsayılan `ES3`'tür):

`tsc {{[-t|--target]}} {{ES5|ES2015|ES2016|ES2017|ES2018|ESNEXT|...}} {{yol/dosya.ts}}`

- Bir TypeScript dosyasını özel bir ada sahip JavaScript dosyasına derle:

`tsc --outFile {{yol/çıktı_dosyası.js}} {{yol/girdi_dosyası.ts}}`

- Bir TypeScript projesinin `tsconfig.json` dosyasında tanımlanan tüm `.ts` dosyalarını derle (mevcut çalışma dizinindeki projeyi derlemek için `--build` atlanabilir):

`tsc {{[-b|--build]}} {{yol/tsconfig.json}}`

- Derleyiciyi bir metin dosyasından alınan komut satırı seçenekleri ve argümanlarıyla çalıştır:

`tsc @{{argümanlar.txt}}`

- Birden fazla JavaScript dosyasında tür denetimi yap ve yalnızca hataları göster:

`tsc --allowJs --checkJs --noEmit {{src/**/*.js}}`

- Derleyiciyi, kod değiştiğinde otomatik olarak yeniden derleyen izleme modunda çalıştır:

`tsc {{[-w|--watch]}}`
