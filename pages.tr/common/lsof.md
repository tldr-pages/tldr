# lsof

> Açık dosyaları ve bunlara karşılık gelen süreçleri listele.
> Not: Başkalarının açtığı dosyaları listelemek için root yetkisi gerekir.
> Daha fazla bilgi için: <https://manned.org/lsof>.

- Belirli bir dosyayı açık tutan süreçleri bul:

`lsof {{yol/dosya}}`

- Yerel bir internet portunu kullanan süreci bul:

`lsof -i :{{port}}`

- Yalnızca süreç kimliğini (PID) yazdır:

`lsof -t {{yol/dosya}}`

- Belirli bir kullanıcının açtığı dosyaları listele:

`lsof -u {{kullanıcı_adı}}`

- Belirli bir komutun ya da sürecin açtığı dosyaları listele:

`lsof -c {{süreç_veya_komut_adı}}`

- PID'si verilen belirli bir sürecin açtığı dosyaları listele:

`lsof -p {{süreç_kimliği}}`

- Bir dizindeki açık dosyaları listele:

`lsof +D {{yol/dizin}}`

- Yerel bir IPv6 TCP bağlantı noktasını dinleyen süreci bul, ağ adreslerini ve port numaralarını adlara çözümleme:

`lsof -i6TCP:{{port}} -sTCP:LISTEN -n -P`
