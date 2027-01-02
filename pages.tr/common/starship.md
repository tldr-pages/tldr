# starship

> Her kabukta kullanılabilen sade, çok hızlı ve özelleştirilebilir bir komut istemi.
> `init` gibi bazı alt komutların kendi kullanım dokümantasyonu vardır.
> Daha fazla bilgi için: <https://starship.rs/>.

- Belirtilen kabuk için Starship entegrasyon kodunu yazdır:

`starship init {{bash|elvish|fish|ion|powershell|tcsh|zsh|nu|xonsh|cmd}}`

- Geçerli komut isteminin her bölümünü açıkla ve görüntülenmesi için geçen süreyi göster:

`starship explain`

- Etkin Starship yapılandırmasını yazdır (varsayılan yapılandırma için `--default` kullan):

`starship print-config`

- Desteklenen modülleri listele:

`starship module --list`

- Starship yapılandırmasını varsayılan düzenleyicide düzenle:

`starship config`

- GitHub üzerinde sistem ve Starship yapılandırma bilgileriyle önceden doldurulmuş bir hata bildirim formu aç:

`starship bug-report`

- Belirtilen kabuk için otomatik tamamlama betiğini yazdır:

`starship completions {{bash|elvish|fish|powershell|zsh}}`

- Bir alt komutun yardımını göster:

`starship {{subcommand}} --help`
