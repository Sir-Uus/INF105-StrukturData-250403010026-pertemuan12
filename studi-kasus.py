from praktikum_12 import TaskPriorityQueue


class TriageQueue(TaskPriorityQueue):
    """Antrean triage dengan fitur darurat untuk mengintip pasien."""

    def peek_next_patient(self):
        """Menampilkan pasien paling kritis tanpa menghapusnya - O(1)."""
        level, _, nama = self._heap.peek()
        return (level, nama)


PASIEN = [
    (3, "Andi - Demam Tinggi"),
    (5, "Budi - Flu Ringan"),
    (1, "Citra - Serangan Jantung"),
    (2, "Deni - Patah Tulang"),
    (4, "Eka - Luka Ringan"),
    (1, "Fajar - Sesak Napas Berat"),
]


def tampilkan(label, antrean):
    """Mencetak isi array internal heap."""
    isi = [f"{n.split()[0]}({p})" for p, _, n in antrean._heap._heap]
    print(f"{label:<14}: {isi}")


if __name__ == "__main__":
    antrean = TriageQueue()
    for level, nama in PASIEN:
        antrean.insert_task(level, nama)
        tampilkan("insert " + nama.split()[0], antrean)

    print("\nPasien berikutnya:", antrean.peek_next_patient())
    for _ in range(2):
        print("Dilayani:", antrean.get_highest_priority_task())
        tampilkan("sisa antrean", antrean)

    print("\nSisa pasien:")
    while not antrean.is_empty():
        print("Dilayani:", antrean.get_highest_priority_task())
