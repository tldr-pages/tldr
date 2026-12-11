# nmap

> Ağ keşif aracı ve güvenlik/port tarayıcısı.
> Bazı özellikler (örneğin SYN taraması) yalnızca `nmap` root yetkisiyle çalıştırıldığında etkinleşir.
> Ayrıca bakınız: `hping3`, `masscan`, `naabu`, `rustscan`, `zmap`.
> Daha fazla bilgi için: <https://nmap.org/book/man.html>.

- Uzak bir sunucunun en çok kullanılan 1000 portunu farklı ayrıntı düzeyleriyle tara ([v]erbosity):

`nmap -v{{1|2|3}} {{ip_veya_sunucu_adı}}`

- Bütün bir alt ağda ([s]ub[n]et) ya da tek tek sunucularda çok agresif bir ping taraması yap:

`nmap -T5 -sn {{192.168.0.0/24|ip_veya_sunucu_adı1,ip_veya_sunucu_adı2,...}}`

- Bir dosyadaki sunucular için işletim sistemi tespiti, sürüm tespiti, betik taraması ve traceroute'u etkinleştir:

`sudo nmap -A -iL {{yol/dosya.txt}}`

- Belirli bir port listesini tara ([p]orts; 1'den 65535'e kadar tüm portlar için `-p-` kullan):

`nmap -p {{port1,port2,...}} {{ip_veya_sunucu1,ip_veya_sunucu2,...}}`

- Varsayılan NSE betikleriyle en çok kullanılan 1000 portta servis ve sürüm tespiti yap, sonuçları (`-oA`) çıktı dosyalarına yaz:

`nmap -sC -sV -oA {{top-1000-ports}} {{ip_veya_sunucu1,ip_veya_sunucu2,...}}`

- Hedefleri `default and safe` NSE betikleriyle dikkatli şekilde tara:

`nmap --script "default and safe" {{ip_veya_sunucu1,ip_veya_sunucu2,...}}`

- Mevcut tüm `http-*` NSE betiklerini kullanarak standart 80 ve 443 portlarında ([p]orts) çalışan web sunucularını tara:

`nmap --script "http-*" {{ip_veya_sunucu1,ip_veya_sunucu2,...}} -p 80,443`

- Yavaş bir SYN taraması, 10 rastgele tuzak ([D]ecoy), 53 numaralı kaynak portu, parçalama ([f]ragmentation), rastgele veri kullanarak, DNS çözümlemesi ve sunucu keşfi yapmadan IDS/IPS'i atlat:

`sudo nmap -sS -T1 -D RND:10 --source-port 53 -f --data-length {{16}} -Pn -n {{ip_veya_sunucu}}`
