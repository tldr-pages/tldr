# du

> Penggunaan disk: perkirakan dan rangkum penggunaan ruang oleh berkas dan direktori.
> Lihat juga: `ncdu`.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/du-invocation.html>.

- Tampilkan daftar ukuran direktori beserta subdirektorinya, dalam satuan yang diberikan (B/KiB/MiB):

`du -{{b|k|m}} {{jalan/menuju/direktori}}`

- Tampilkan daftar ukuran direktori beserta subdirektorinya dalam format yang mudah dibaca manusia (yaitu dengan memilih satuan yang sesuai untuk setiap ukuran secara otomatis):

`du {{[-h|--human-readable]}} {{jalan/menuju/direktori}}`

- Tampilkan ukuran satu direktori dalam satuan yang mudah dibaca manusia:

`du {{[-sh|--summarize --human-readable]}} {{jalan/menuju/direktori}}`

- Tampilkan daftar ukuran direktori beserta semua berkas dan direktori di dalamnya dalam format yang mudah dibaca manusia:

`du {{[-ah|--all --human-readable]}} {{jalan/menuju/direktori}}`

- Tampilkan daftar ukuran direktori beserta subdirektorinya dalam format yang mudah dibaca manusia, hingga kedalaman `n` tingkat:

`du {{[-h|--human-readable]}} {{[-d|--max-depth]}} {{n}} {{jalan/menuju/direktori}}`

- Tampilkan daftar ukuran semua berkas `.jpg` di direktori saat ini dalam format yang mudah dibaca manusia, lalu sertakan total kumulatif di akhir:

`du {{[-ch|--total --human-readable]}} *.jpg`

- Tampilkan daftar semua berkas dan direktori (termasuk yang tersembunyi) yang ukurannya di atas ambang tertentu (berguna untuk menyelidiki apa yang sebenarnya menghabiskan ruang):

`du {{[-ah|--all --human-readable]}} {{[-t|--threshold]}} {{1G|1024M|1048576K}} .[^.]* *`
