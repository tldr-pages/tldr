# tmux

> Terminal çoklayıcı.
> Pencereler, bölmeler ve daha fazlasını içeren birden çok oturuma olanak tanır.
> Ayrıca bakınız: `zellij`, `screen`, `herdr`.
> Daha fazla bilgi için: <https://github.com/tmux/tmux>.

- Yeni bir oturum başlat:

`tmux`

- Adlandırılmış yeni bir oturum ([s]ession) başlat:

`tmux {{[new|new-session]}} -s {{isim}}`

- Mevcut oturumları listele:

`tmux {{[ls|list-sessions]}}`

- Adlandırılmış bir oturuma bağlan (en son kullanılan oturuma bağlanmak için hedef ([t]arget) yazılmayabilir):

`tmux {{[a|attach]}} -t {{isim}}`

- Geçerli oturumdan ayrıl (bir tmux oturumunun içindeyken):

`<Ctrl b><d>`

- Yeni bir pencere oluştur (bir tmux oturumunun içindeyken):

`<Ctrl b><c>`

- Oturumlar ve pencereler arasında geçiş yap (bir tmux oturumunun içindeyken):

`<Ctrl b><w>`

- Bir oturumu hedef ([t]arget) adıyla sonlandır:

`tmux kill-session -t {{isim}}`
