# zoxide

> En sık kullanılan dizinleri takip eder.
> En iyi eşleşmeyi bulmak için bir sıralama algoritması kullanır.
> Daha fazla bilgi için: <https://manned.org/zoxide>.

- Adında `string` geçen en yüksek puanlı dizini bul:

`zoxide query string`

- Adında sırasıyla `string1` ve `string2` geçen en yüksek puanlı dizini bul:

`zoxide query string1 string2`

- Etkileşimli dizin araması başlat (`fzf` gerektirir):

`zoxide query {{[-i|--interactive]}}`

- Bir dizin ekle veya puanını artır:

`zoxide add {{path/to/directory}}`

- Bir dizini `zoxide` veritabanından kaldır:

`zoxide remove {{path/to/directory}}`

- Komut takma adları (`z`, `zi`) için kabuk yapılandırmasını oluştur:

`zoxide init {{bash|elvish|fish|nushell|posix|powershell|tcsh|xonsh|zsh}}`
