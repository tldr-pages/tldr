# killall

> Bir sürecin adıyla eşleşen tüm örneklerine sonlandırma sinyali gönder (ad tam olarak eşleşmelidir).
> `SIGKILL` ve `SIGSTOP` dışındaki tüm sinyaller süreç tarafından yakalanabilir, bu da sürecin düzgün şekilde kapanmasını sağlar.
> Daha fazla bilgi için: <https://manned.org/killall>.

- Bir süreci varsayılan `SIGTERM` (sonlandır) sinyaliyle sonlandır:

`killall {{süreç_adı}}`

- Kullanılabilir sinyal adlarını listele (`SIG` öneki olmadan kullanılır):

`killall {{[-l|--list]}}`

- Sonlandırmadan önce etkileşimli olarak onay iste:

`killall {{[-i|--interactive]}} {{süreç_adı}}`

- Bir süreci, `<Ctrl c>` tuşlarına basınca gönderilenle aynı sinyal olan `SIGINT` (kesme) sinyaliyle sonlandır:

`killall {{[-2|-SIGINT]}} {{süreç_adı}}`

- Bir süreci zorla sonlandır:

`killall {{[-9|-SIGKILL]}} {{süreç_adı}}`
