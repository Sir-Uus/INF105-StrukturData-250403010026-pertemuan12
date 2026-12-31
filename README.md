# Praktikum 12 — Implementasi Binary Heap (Min/Max-Heap), Heapify Up/Down, & ADT Priority Queue

## Identitas Mahasiswa

- **Nama** : Muhammad Firdaus
- **NIM** : 250403010026
- **Kelas** : B

---

### Pertanyaan Analisis 1

![Hasil Tugas 1](./img/tugas1.png)

Binary Heap selalu berbentuk complete binary tree, jadi elemennya bisa disimpan berurutan di array tanpa celah. Posisi parent dan anak cukup dihitung dari indeks ((i-1)//2, 2i+1, 2i+2), sehingga pointer tidak diperlukan. BST bentuknya bisa miring, sehingga kalau disimpan di array akan banyak slot kosong.
