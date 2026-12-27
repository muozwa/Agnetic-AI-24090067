# Praktikum 3: Guardrail Tanggal Booking dan Pengujian

## Tujuan
Mencegah agen memproses booking untuk tanggal yang sudah lewat, lebih dari 7 hari ke depan, atau berformat salah.

## Perubahan Kode
| File | Lokasi di proyek | Perubahan |
|---|---|---|
| `guardrails.py` | `app/agent/` | Fungsi `validate_booking_date` |
| `graph.py` | `app/agent/` | Validasi sebelum cek ketersediaan dan booking |
| `server.py` | `app/mcp_server/` | Validasi pada tool MCP `book_meeting_room` |
| `test_praktikum3.py` | folder utama proyek | 7 kasus uji |

Validasi ditulis di kode, sehingga tidak bergantung pada keputusan model AI.

## Hasil Unit Test
Menjalankan `pytest test_praktikum3.py`: 7 lulus.

| Masukan (relatif terhadap hari uji) | Harapan |
|---|---|
| Hari ini, +1, +7 hari | Diterima |
| -1, +8, +30 hari | Ditolak |
| Format salah ("besok") | Ditolak |

## Keterbatasan
- Unit test hanya menguji fungsi validasi, belum seluruh alur agen.
- Jam yang sudah lewat pada hari yang sama belum divalidasi.

![Hasil pytest](screenshots/hasil-pytest.png)

## Pengujian Lewat Chat
Perintah: booking RM-A tanggal 2027-01-10 (14 hari setelah hari uji, 27 Desember 2026).

Permintaan ditolak pada tool `check_room_availability` karena lebih dari 7 hari ke depan (5 langkah, 3,5 detik).

![Booking ditolak](screenshots/booking-ditolak.png)

## Temuan: Jawaban AI Tidak Akurat
- Nama hari yang disebut AI salah. 28, 29, dan 30 Desember 2026 adalah Senin, Selasa, dan Rabu. 2 dan 3 Januari 2027 adalah Sabtu dan Minggu.
- AI menyebut tanggal alternatif "masih tersedia", padahal ketersediaannya tidak dicek.

Artinya, guardrail di kode berhasil menahan tindakan, tetapi teks jawaban model tetap perlu diverifikasi.
