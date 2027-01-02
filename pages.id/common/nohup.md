# nohup

> Biarkan proses tetap berjalan saat terminal dihentikan.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/nohup-invocation.html>.

- Jalankan proses yang dapat tetap berjalan setelah terminal dihentikan:

`nohup {{perintah}} {{argumen1 argumen2 ...}}`

- Jalankan `nohup` dalam mode latar belakang:

`nohup {{perintah}} {{argumen1 argumen2 ...}} &`

- Jalankan skrip shell yang dapat tetap berjalan setelah terminal dihentikan:

`nohup {{jalan/menuju/skrip.sh}} &`

- Jalankan proses dan tulis keluarannya ke berkas tertentu:

`nohup {{perintah}} {{argumen1 argumen2 ...}} >{{jalan/menuju/berkas_keluaran}} &`
