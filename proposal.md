Proposal Proyek Akhir Sistem Operasi

Nama: Dea Ayu Alleyvani
NIM: 260202995
Program Studi: Informatika

Judul

Pengaruh Pembatasan Memori dan Jumlah Thread terhadap Kinerja Container Docker dan Model LLM.

Latar Belakang

Docker memungkinkan aplikasi dijalankan dalam container dengan pembatasan sumber daya. Pengaturan memori dan CPU dapat memengaruhi kinerja aplikasi yang berjalan di dalam container. Oleh karena itu, diperlukan pengujian untuk mengetahui pengaruh perubahan sumber daya terhadap performa aplikasi dan model bahasa berukuran kecil.

Tujuan

1. Mengetahui pengaruh pengurangan kapasitas memori terhadap container.
2. Mengetahui pengaruh penambahan jumlah thread terhadap kinerja pemrosesan.
3. Memahami penerapan cgroups dalam pengaturan sumber daya Docker.

Rencana Pengujian

Bagian A: Pengurangan Memori

Pengujian dilakukan dengan memberikan batas memori yang berbeda pada container.

Prediksi:

* Semakin kecil batas memori, semakin besar kemungkinan aplikasi mengalami kegagalan karena kehabisan memori.
* Jika kebutuhan memori aplikasi melebihi batas yang diberikan, container dapat dihentikan oleh sistem.
* Penggunaan memori yang cukup akan membuat aplikasi lebih stabil.

Alasan: Docker menggunakan cgroups untuk membatasi penggunaan sumber daya, termasuk memori.

Bagian B: Penambahan Jumlah Thread

Pengujian dilakukan dengan meningkatkan jumlah thread yang digunakan dalam pemrosesan.

Prediksi:

* Penambahan thread dapat meningkatkan kecepatan pemrosesan jika pekerjaan dapat dibagi secara paralel.
* Penambahan thread yang terlalu banyak belum tentu meningkatkan kinerja.
* Persaingan penggunaan CPU dan memori dapat menyebabkan peningkatan overhead.

Alasan: Jumlah thread yang lebih banyak memungkinkan pekerjaan diproses secara bersamaan, tetapi hasilnya tetap bergantung pada kemampuan CPU dan jenis pekerjaan.

Hasil yang Diharapkan

Eksperimen diharapkan dapat menunjukkan hubungan antara pembatasan sumber daya dan kinerja container. Hasil pengujian akan dicatat dalam file CSV dan digunakan untuk membandingkan setiap konfigurasi.

Kesimpulan yang Diharapkan

Pengaturan memori dan jumlah thread merupakan faktor penting dalam menentukan kinerja container. Konfigurasi sumber daya yang tepat diperlukan agar aplikasi dapat berjalan secara stabil dan efisien.
