# eslint

> JavaScript ve JSX için eklentilerle genişletilebilen bir kod denetleme aracı.
> Daha fazla bilgi için: <https://eslint.org/docs/latest/use/command-line-interface>.

- ESLint yapılandırma dosyasını oluştur:

`eslint --init`

- Bir veya daha fazla dosyayı denetle:

`eslint {{yol/dosya1.js yol/dosya2.js ...}}`

- Denetim sorunlarını düzelt:

`eslint --fix`

- Belirtilen yapılandırma dosyasını kullanarak denetle:

`eslint {{[-c|--config]}} {{yol/yapılandırma_dosyası}} {{yol/dosya1.js yol/dosya2.js ...}}`
