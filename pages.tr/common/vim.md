# vim

> Vim (Vi IMproved), farklı metin düzenleme türleri için birkaç kip sunan bir komut satırı metin düzenleyicisi.
> Normal kipte `<i>` tuşuna basmak ekleme kipine geçirir. `<Esc>` tuşuna basmak, Vim komutlarının kullanılabildiği normal kipe geri döndürür.
> Ayrıca bakınız: `vimdiff`, `vimtutor`, `nvim`, `gvim`.
> Daha fazla bilgi için: <https://www.vim.org/>.

- Bir dosya aç:

`vim {{yol/dosya}}`

- Bir dosyayı belirli bir satır numarasında aç:

`vim +{{satır_numarası}} {{yol/dosya}}`

- Vim'in yardım kılavuzunu görüntüle:

`<:>help<Enter>`

- Geçerli arabelleği kaydet ve çık:

`{{<Esc><Z><Z>|<Esc><:>x<Enter>|<Esc><:>wq<Enter>}}`

- Normal kipe geç ve son işlemi geri al:

`<Esc><u>`

- Dosyada bir desen ara (sonraki/önceki eşleşmeye gitmek için `<n>`/`<N>` tuşuna bas):

`</>{{arama_deseni}}<Enter>`

- Tüm dosyada `regex` kullanarak bul ve değiştir:

`<:>%s/{{normal_ifade}}/{{yerine_konacak}}/g<Enter>`

- Satır numaralarını göster:

`<:>set nu<Enter>`
