# Praktikum 12 — Implementasi Binary Heap (Min/Max-Heap), Heapify Up/Down, & ADT Priority Queue

## Identitas Mahasiswa

- **Nama** : Muhammad Firdaus
- **NIM** : 250403010026
- **Kelas** : B

---

### Pertanyaan Analisis 1

![Hasil Tugas 1](./img/tugas1.png)

Binary Heap selalu berbentuk complete binary tree, jadi elemennya bisa disimpan berurutan di array tanpa celah. Posisi parent dan anak cukup dihitung dari indeks ((i-1)//2, 2i+1, 2i+2), sehingga pointer tidak diperlukan. BST bentuknya bisa miring, sehingga kalau disimpan di array akan banyak slot kosong.

---

### Pertanyaan Analisis 2

![Hasil Tugas 2](./img/tugas2.png)

insert(95): 95 ditambahkan di akhir, lalu naik dengan menukar posisi terhadap 30, 80, dan 90.
[95, 90, 70, 80, 10, 60, 50, 30]

extract_max(): 95 diambil, 30 dipindahkan ke root, lalu turun dengan menukar posisi terhadap 90 dan 80.
[90, 80, 70, 30, 10, 60, 50]

---

### Pertanyaan Analisis 3

![Hasil Tugas 3](./img/tugas3.png)

counter menjadi penentu saat prioritas sama, sehingga tugas yang masuk lebih dulu dikerjakan lebih dulu (FIFO). Tanpa counter, Python membandingkan nama tugas secara alfabetis, sehingga "Handle Memory Fault" akan mendahului "Interrupt Keyboard

---

## Hasil Unittest

![Hasil Unittest](./img/tugas4.png)

Menjalankan `python -m unittest test_praktikum_12.py`: 5 tes lulus (`OK`), mencakup operasi MinHeap, MaxHeap, `heap_sort_ascending()`, tie-breaker `TaskPriorityQueue`, serta penanganan `IndexError` saat heap/antrean kosong.
