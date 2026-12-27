"""Antrean Triage IGD RS Kanjuruhan Medika - Min-Heap di atas array 1D (0-based)."""


class TaskPriorityQueue:
    """Min-Heap. Kunci: (level, urutan_datang), makin kecil makin diprioritaskan."""

    def __init__(self):
        self._heap = []   # elemen: (level, urutan_datang, nama)
        self._urutan = 0  # tie-breaker agar level yang sama tetap FIFO

    def __len__(self):
        return len(self._heap)

    def insert(self, level, nama):
        if level not in (1, 2, 3, 4, 5):
            raise ValueError("Level triage harus 1 sampai 5")
        self._urutan += 1
        self._heap.append((level, self._urutan, nama))
        self._sift_up(len(self._heap) - 1)

    def extract_min(self):
        if not self._heap:
            return None
        terkecil = self._heap[0]
        terakhir = self._heap.pop()
        if self._heap:
            self._heap[0] = terakhir
            self._sift_down(0)
        return terkecil[0], terkecil[2]

    def peek_next_patient(self):
        """Lihat pasien paling kritis tanpa menghapusnya, O(1)."""
        if not self._heap:
            return None
        level, _, nama = self._heap[0]
        return level, nama

    def isi_array(self):
        return [(level, nama.split(" - ")[0]) for level, _, nama in self._heap]

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self._heap[i][:2] >= self._heap[parent][:2]:
                break
            self._heap[i], self._heap[parent] = self._heap[parent], self._heap[i]
            i = parent

    def _sift_down(self, i):
        n = len(self._heap)
        while True:
            kiri, kanan, kecil = 2 * i + 1, 2 * i + 2, i
            if kiri < n and self._heap[kiri][:2] < self._heap[kecil][:2]:
                kecil = kiri
            if kanan < n and self._heap[kanan][:2] < self._heap[kecil][:2]:
                kecil = kanan
            if kecil == i:
                return
            self._heap[i], self._heap[kecil] = self._heap[kecil], self._heap[i]
            i = kecil


def main():
    pasien_masuk = [
        (3, "Andi - Demam Tinggi"),
        (5, "Budi - Flu Ringan"),
        (1, "Citra - Serangan Jantung"),
        (2, "Deni - Patah Tulang"),
        (4, "Eka - Luka Ringan"),
        (1, "Fajar - Sesak Napas Berat"),
    ]
    antrean = TaskPriorityQueue()

    print("=== REGISTRASI PASIEN ===")
    for level, nama in pasien_masuk:
        antrean.insert(level, nama)
        print(f"Masuk  : L{level} {nama}")
        print(f"  Array: {antrean.isi_array()}")

    level, nama = antrean.peek_next_patient()
    print(f"\nPasien berikutnya (peek): L{level} {nama}")
    print(f"Jumlah antrean setelah peek: {len(antrean)}")

    print("\n=== URUTAN PELAYANAN ===")
    nomor = 1
    while antrean:
        level, nama = antrean.extract_min()
        print(f"{nomor}. L{level} {nama}")
        print(f"   Sisa array: {antrean.isi_array()}")
        nomor += 1


if __name__ == "__main__":
    main()
