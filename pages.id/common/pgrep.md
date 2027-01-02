# pgrep

> Cari proses berdasarkan nama.
> Informasi lebih lanjut: <https://keith.github.io/xcode-man-pages/pgrep.1.html>.

- Tampilkan PID semua proses berjalan yang string perintahnya cocok:

`pgrep {{nama_proses}}`

- Cetak nama proses beserta PID-nya (keluaran panjang [l]):

`pgrep -l {{nama_proses}}`

- Cocokkan proses dengan daftar argumen lengkap ([f]), bukan hanya dengan nama proses:

`pgrep -f "{{nama_proses}} {{parameter}}"`

- Cetak PID beserta daftar ([l]) argumen lengkap ([f]) untuk setiap proses yang cocok:

`pgrep -fl "{{nama_proses}}"`

- Cari proses yang dijalankan oleh pengg[u]na tertentu (UID efektif):

`pgrep -u {{nama_pengguna}} {{nama_proses}}`

- Pilih hanya proses terbaru ([n]) yang cocok (yang paling akhir dimulai):

`pgrep -n {{nama_proses}}`
