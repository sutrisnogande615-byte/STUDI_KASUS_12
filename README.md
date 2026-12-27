# Studi Kasus Antrean Triage IGD RS Kanjuruhan Medika

NAMA: sutrisno gande ·
 NIM: 250403010013

## Latar Belakang

Antrean FIFO membuat pasien ringan yang datang lebih awal dilayani sebelum pasien serangan jantung. Antrean dirancang ulang memakai Min-Heap di atas array 1D: level lebih kecil berarti prioritas lebih tinggi.

| Level | Kategori | Contoh |
| --- | --- | --- |
| 1 | Resusitasi / Kritis | Henti jantung, sesak napas berat |
| 2 | Emergensi | Patah tulang terbuka, pendarahan aktif |
| 3 | Urgensi | Demam tinggi, nyeri perut hebat |
| 4 | Semi-Urgensi | Luka robek ringan, keseleo |
| 5 | Non-Urgensi | Flu ringan, kontrol rutin |

## Tahap 1: Heap Tracing

Pasien dibandingkan dengan kunci **(level, urutan datang)**. Jika level sama, yang datang lebih dulu menang. Pada array 0-based: parent = (i − 1) // 2, left = 2i + 1, right = 2i + 2.

Notasi `Citra(1)` berarti Citra dengan level 1.

### Insert pasien 1 sampai 6 (Sift-Up)

**1. Andi masuk** (menjadi root)

Array: `[Andi(3)]`

```text
Andi(3)
```

**2. Budi masuk** (5 > 3, tetap di indeks 1)

Array: `[Andi(3), Budi(5)]`

```text
    Andi(3)
    /
Budi(5)
```

**3. Citra masuk** (indeks 2: 1 < 3, tukar dengan Andi)

Array: `[Citra(1), Budi(5), Andi(3)]`

```text
      Citra(1)
      /      \
  Budi(5)   Andi(3)
```

**4. Deni masuk** (indeks 3: 2 < 5, tukar dengan Budi; 2 > 1, berhenti)

Array: `[Citra(1), Deni(2), Andi(3), Budi(5)]`

```text
           Citra(1)
          /        \
     Deni(2)      Andi(3)
     /
 Budi(5)
```

**5. Eka masuk** (indeks 4: 4 > 2, tetap)

Array: `[Citra(1), Deni(2), Andi(3), Budi(5), Eka(4)]`

```text
           Citra(1)
          /        \
     Deni(2)      Andi(3)
     /     \
 Budi(5)  Eka(4)
```

**6. Fajar masuk** (indeks 5: 1 < 3, tukar dengan Andi)

Di indeks 2, parent Citra juga level 1 tetapi datang lebih dulu, sehingga Fajar berhenti dan tidak menggeser Citra.

Array: `[Citra(1), Deni(2), Fajar(1), Budi(5), Eka(4), Andi(3)]`

```text
           Citra(1)
          /        \
     Deni(2)      Fajar(1)
     /     \      /
 Budi(5) Eka(4) Andi(3)
```

### Extract 1: keluar Citra(1)

Andi (elemen terakhir) dipindah ke indeks 0.

Array: `[Andi(3), Deni(2), Fajar(1), Budi(5), Eka(4)]`

```text
           Andi(3)
          /       \
     Deni(2)     Fajar(1)
     /     \
 Budi(5)  Eka(4)
```

Sift-Down: anak terkecil Fajar(1) di indeks 2, tukar. Andi tidak punya anak, berhenti.

Array: `[Fajar(1), Deni(2), Andi(3), Budi(5), Eka(4)]`

```text
           Fajar(1)
          /        \
     Deni(2)      Andi(3)
     /     \
 Budi(5)  Eka(4)
```

### Extract 2: keluar Fajar(1)

Eka (elemen terakhir) dipindah ke indeks 0.

Array: `[Eka(4), Deni(2), Andi(3), Budi(5)]`

```text
            Eka(4)
          /        \
     Deni(2)      Andi(3)
     /
 Budi(5)
```

Sift-Down: anak terkecil Deni(2), tukar. Di indeks 1, anaknya Budi(5) lebih besar dari 4, berhenti.

Array: `[Deni(2), Eka(4), Andi(3), Budi(5)]`

```text
           Deni(2)
          /       \
      Eka(4)     Andi(3)
     /
 Budi(5)
```

## Tahap 2: Audit Bug Logika

### 1. Parent dan anak jika Fajar di indeks 4

- Parent = (4 − 1) // 2 = **1**
- Left child = 2(4) + 1 = **9**
- Right child = 2(4) + 2 = **10**

Pada antrean 6 pasien, indeks valid hanya 0 sampai 5. Indeks 9 dan 10 tidak ada, sehingga node di indeks 4 adalah daun.

Indeks 4 adalah pengandaian dari soal. Pada tracing Tahap 1, Fajar sebenarnya berada di **indeks 2**: parent = 0 (Citra), left child = 5 (Andi), right child = 6 (tidak ada).

### 2. Mengapa elemen terakhir dipindah ke indeks 0

**Efisiensi.** Menghapus indeks 0 lalu menggeser semua elemen ke kiri membutuhkan O(n). Mengambil elemen terakhir hanya O(1), lalu Sift-Down paling banyak setinggi pohon, sehingga totalnya **O(log n)**.

**Struktur heap tetap benar.** Menggeser elemen mengubah hubungan parent dan anak. Jika Citra dihapus lalu array digeser, hasilnya `[Deni(2), Fajar(1), Budi(5), Eka(4), Andi(3)]`. Deni menjadi parent Fajar padahal Fajar lebih kritis, sehingga aturan Min-Heap rusak. Memindahkan elemen terakhir menjaga bentuk complete binary tree, sehingga hanya satu jalur yang perlu diperbaiki.

## Tahap 3: Simulasi Python

`peek_next_patient()` hanya membaca indeks 0, sehingga O(1) dan tidak mengubah antrean.

```python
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
```

### Keluaran program (diringkas)
![alt text](image-1.png)
![alt text](image.png)

```

## Bahan Pitching

1. **Masalah:** antrean FIFO membuat pasien serangan jantung menunggu di belakang pasien flu.
2. **Solusi:** Min-Heap, dengan level terkecil selalu berada di indeks 0.
3. **Tie-breaker:** Citra dan Fajar sama-sama level 1, tetapi Citra datang lebih dulu sehingga dilayani pertama.
4. **Demo:** peek menampilkan Citra tanpa menghapusnya, lalu urutan keluar adalah Citra, Fajar, Deni, Andi, Eka, Budi.
5. **Kompleksitas:** insert O(log n), extract_min O(log n), peek O(1).

## Kesimpulan

Min-Heap dengan tie-breaker urutan kedatangan mendahulukan pasien paling kritis dan tetap adil bagi pasien yang levelnya sama.
