# eza

> `exa` tabanlı, güncel tutulan modern bir `ls` alternatifi.
> Daha fazla bilgi için: <https://github.com/eza-community/eza>.

- Her satırda bir dosya listele:

`eza {{[-1|--oneline]}}`

- Gizli dosyalar dahil tüm dosyaları listele:

`eza {{[-a|--all]}}`

- Tüm dosyaları uzun biçimde listele (izinler, sahiplik, boyut ve değişiklik tarihi):

`eza {{[-al|--all --long]}}`

- Dosyaları büyükten küçüğe sırala:

`eza {{[-r|--reverse]}} {{[-s|--sort]}} {{size}}`

- Dosya ağacını üç düzey derinliğe kadar göster:

`eza {{[-lT|--long --tree]}} {{[-L|--level]}} 3`

- Dosyaları değişiklik tarihine göre en eskiden en yeniye sırala:

`eza {{[-l|--long]}} {{[-s|--sort]}} {{modified}}`

- Dosyaları sütun başlıkları, simgeler ve Git durumlarıyla listele:

`eza {{[-lh|--long --header]}} --icons --git`

- `.gitignore` dosyasında belirtilen dosyaları listeleme:

`eza --git-ignore`
