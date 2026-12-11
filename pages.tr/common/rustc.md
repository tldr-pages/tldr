# rustc

> Rust derleyicisi.
> Rust projelerinde `rustc` doğrudan çağrılmak yerine genellikle `cargo` kullanılır.
> Daha fazla bilgi için: <https://doc.rust-lang.org/stable/rustc/>.

- Bir ikili (binary) crate derle:

`rustc {{yol/main.rs}}`

- Optimizasyonlarla derle (`s` ikili dosya boyutunu küçültmeye yönelik optimize eder; `z` aynı amaçla daha da yoğun optimizasyon yapar):

`rustc {{[-C|--codegen]}} lto {{[-C|--codegen]}} opt-level={{0|1|2|3|s|z}} {{yol/main.rs}}`

- Hata ayıklama bilgisiyle derle:

`rustc {{[-g|--codegen debuginfo=2]}} {{yol/main.rs}}`

- Bir hata mesajını açıkla:

`rustc --explain {{hata_kodu}}`

- Geçerli işlemcinin mimarisine özgü optimizasyonlarla derle:

`rustc {{[-C|--codegen]}} target-cpu={{native}} {{yol/main.rs}}`

- Hedef listesini görüntüle (Not: Bir hedef için derleme yapabilmek için önce o hedefi `rustup` ile eklemen gerekir):

`rustc --print target-list`

- Belirli bir hedef için derle:

`rustc --target {{hedef_üçlüsü}} {{yol/main.rs}}`

- Yardımı görüntüle:

`rustc {{[-h|--help]}}`
