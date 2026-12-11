# xargs

> Başka bir komuttan, bir dosyadan vb. boru ile gelen argümanlarla bir komut çalıştır.
> Girdi tek bir metin bloğu olarak ele alınır ve boşluk, sekme, satır sonu ve dosya sonu karakterlerinde ayrı parçalara bölünür.
> Ayrıca bakınız: `parallel`.
> Daha fazla bilgi için: <https://www.gnu.org/software/findutils/manual/find.html#xargs-options>.

- Girdi verisini argüman olarak kullanarak bir komut çalıştır:

`{{argüman_kaynağı}} | xargs {{komut}}`

- Girdi verisi üzerinde zincirlenmiş birden fazla komut çalıştır:

`{{argüman_kaynağı}} | xargs sh -c "{{komut1}} && {{komut2}} | {{komut3}}"`

- Her argüman için yeni bir komut çalıştır:

`{{argüman_kaynağı}} | xargs {{[-n|--max-args]}} 1 {{komut}}`

- Paralel süreç sınırını 10'a çıkar (varsayılan 1'dir; 0 mümkün olduğunca çok süreç demektir):

`{{argüman_kaynağı}} | xargs {{[-P|--max-procs]}} 10 {{[-n|--max-args]}} {{1}} {{komut}}`

- Komutu her girdi satırı için bir kez çalıştır ve yer tutucunun (burada `_` ile gösterilir) geçtiği her yeri o girdi satırıyla değiştir:

`{{argüman_kaynağı}} | xargs -I _ {{komut}} _ {{isteğe_bağlı_ek_argümanlar}}`

- Komutu çalıştırmadan önce kullanıcıdan onay iste (`y` veya `Y` ile onayla):

`{{argüman_kaynağı}} | xargs {{[-p|--interactive]}} {{komut}}`

- Bir komuta verilecek argümanları bir dosyadan oku:

`xargs {{[-a|--arg-file]}} {{yol/dosya}} {{komut}}`

- Komutun etkileşimli girdi için terminale erişmesine izin ver:

`{{argüman_kaynağı}} | xargs {{[-o|--open-tty]}} {{komut}}`
