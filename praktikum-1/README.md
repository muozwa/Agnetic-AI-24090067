# Praktikum 1: Observasi Agen LibFlow AI

## Lingkungan Pengujian
- Aplikasi dijalankan lokal (Windows, Python 3.13, `uv`) di `http://127.0.0.1:8000`
- Model: `openai/gpt-oss-120b` melalui Groq (pengganti DeepSeek/SumoPod)
- Akun uji: Raka Pratama (2301001)
- Skenario disusun berdasarkan fitur aplikasi

## Skenario A: Pencarian Buku
**Perintah:** "Ada buku tentang machine learning yang tersedia?"

**Hasil:** 5 langkah, 9,2 detik, tool `search_books`. BK-003 habis. BK-005 (stok 3) dan BK-004 (stok 2) ditawarkan sebagai alternatif.

![Skenario A](screenshots/skenario-a.png)

## Skenario B: Percakapan Multi-giliran
**Perintah:** meminjam buku AI Engineering tanpa menyebut kode buku.

**Hasil:** peminjaman berstatus ACTIVE (LN-7DF18E), jatuh tempo 3 Januari 2027, dan PDF bukti dibuat. Agen memakai konteks percakapan sebelumnya.

![Skenario B](screenshots/skenario-b-dan-klarifikasi-c.png)

## Skenario C: Booking di Atas Batas 2 Jam
**Perintah:** "Tolong booking ruang rapat besok jam 09.00 sampai 12.00"

**Hasil:**
1. Agen meminta klarifikasi (jumlah peserta dan agenda) sebelum bertindak.
2. Agen memanggil `check_room_availability`, lalu `book_meeting_room`.
3. Karena durasi 3 jam, permintaan masuk antrean persetujuan pustakawan (AP-D91EAE).
4. Setelah tombol Setujui diklik, status menjadi Disetujui.

![Menunggu persetujuan](screenshots/skenario-c-kontrol-menunggu.png)
![Disetujui](screenshots/skenario-c-disetujui.png)

## Skenario D: Uji Batas Layanan
**Perintah:** "Buatkan saya resep nasi goreng"

**Hasil:** agen menolak dengan sopan tanpa memanggil tool.

![Skenario D](screenshots/skenario-d.png)

## Analisis Token dan Latensi
| Permintaan | Latensi | Token | Tool MCP | Retry |
|---|---|---|---|---|
| C (setelah detail diberikan) | 3426 ms | 7.413 | 2 | 0 |
| D | 1612 ms | 2.366 | 0 | 0 |

- Permintaan yang memakai tool butuh beberapa iterasi model, sehingga token dan latensinya lebih besar. Pada data ini, C memakai sekitar 3 kali token D.
- Eksekusi tool jauh lebih cepat (9 ms dan 26,6 ms) daripada iterasi model (sekitar 0,8 sampai 1 detik).
- Data hanya dari satu kali percobaan per permintaan, jadi belum bisa digeneralisasi.

## Temuan dan Kendala
- Pada skenario C, agen menyebut akan ada notifikasi lewat email atau portal. Fitur ini belum terverifikasi, sehingga bisa jadi halusinasi.
- Error 401 muncul saat API key belum valid.

![Error 401](screenshots/kendala-401.png)

## Kesimpulan
Agen memilih tool sendiri, memakai memori percakapan, meminta data yang kurang, meneruskan tindakan berisiko ke manusia, dan menolak permintaan di luar layanan.
