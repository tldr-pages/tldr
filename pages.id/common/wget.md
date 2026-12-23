# wget

> Unduh berkas dari Web.
> Mendukung HTTP, HTTPS, dan FTP.
> Lihat juga: `wcurl`, `curl`.
> Informasi lebih lanjut: <https://www.gnu.org/software/wget/manual/wget.html>.

- Unduh isi URL ke dalam berkas (dalam contoh ini bernama "foo"):

`wget {{https://example.com/foo}}`

- Unduh isi URL ke dalam berkas tertentu:

`wget {{[-O|--output-document]}} {{jalan/menuju/berkas}} {{https://example.com/foo}}`

- Unduh satu halaman web beserta semua sumber dayanya (skrip, stylesheet, gambar, dll.) dengan jeda 3 detik di antara setiap permintaan:

`wget {{[-pkw|--page-requisites --convert-links --wait]}} 3 {{https://example.com/suatu_halaman.html}}`

- Unduh semua berkas yang terdaftar di dalam direktori beserta subdirektorinya (tidak mengunduh elemen halaman yang tertanam):

`wget {{[-mnp|--mirror --no-parent]}} {{https://example.com/suatu_jalur/}}`

- Batasi kecepatan unduhan dan jumlah percobaan ulang koneksi:

`wget --limit-rate {{300k}} {{[-t|--tries]}} {{100}} {{https://example.com/suatu_jalur/}}`

- Unduh berkas dari server HTTP menggunakan Basic Auth (juga berlaku untuk FTP):

`wget --user {{nama_pengguna}} --password {{kata_sandi}} {{https://example.com}}`

- Lanjutkan unduhan yang belum selesai:

`wget {{[-c|--continue]}} {{https://example.com}}`

- Unduh semua URL yang tersimpan dalam berkas teks ke direktori tertentu:

`wget {{[-P|--directory-prefix]}} {{jalan/menuju/direktori}} {{[-i|--input-file]}} {{jalan/menuju/URLs.txt}}`
