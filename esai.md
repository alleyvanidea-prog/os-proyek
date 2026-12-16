Perbandingan Container dan Virtual Machine

Container dan Virtual Machine (VM) merupakan teknologi yang digunakan untuk menjalankan aplikasi dalam lingkungan terpisah. Keduanya memiliki fungsi yang hampir sama, tetapi mempunyai cara kerja yang berbeda.

Container menggunakan fitur isolasi dari sistem operasi, seperti namespaces dan cgroups. Container berbagi kernel dengan sistem operasi utama, sehingga lebih ringan dan membutuhkan sumber daya lebih sedikit. Sementara itu, Virtual Machine menjalankan sistem operasi sendiri melalui hypervisor. Oleh karena itu, VM biasanya membutuhkan sumber daya lebih besar dibandingkan container.

Dalam praktikum ini, Docker digunakan untuk menjalankan program Python di dalam container. Pengujian dilakukan dengan memberikan batas memori sebesar 64 MB. Berdasarkan hasil pengujian, program terus menggunakan memori hingga melewati batas yang ditentukan. Docker kemudian menghentikan container secara otomatis.

Hasil pemeriksaan menunjukkan exit code 137 dan status OOMKilled bernilai true. Hal ini menunjukkan bahwa pembatasan memori melalui Docker bekerja dan dapat digunakan untuk mengendalikan penggunaan sumber daya aplikasi.

Berdasarkan pengamatan tersebut, container memiliki kelebihan dalam hal penggunaan sumber daya dan kemudahan menjalankan aplikasi secara terisolasi. Namun, container tetap bergantung pada kernel sistem operasi utama. Sebaliknya, VM menyediakan lingkungan sistem operasi yang lebih mandiri, tetapi membutuhkan sumber daya lebih besar.

Kesimpulannya, container lebih sesuai untuk menjalankan aplikasi secara ringan dan efisien, sedangkan VM lebih sesuai ketika diperlukan lingkungan sistem operasi yang terpisah secara penuh.
