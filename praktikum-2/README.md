# Praktikum 2: Menambah Tool `list_my_loans`

## Tujuan
Agar agen bisa menampilkan daftar buku yang sedang dipinjam anggota.

## Perubahan Kode
| File | Lokasi di proyek | Perubahan |
|---|---|---|
| `graph.py` | `app/agent/` | Mendaftarkan tool di `TOOL_DEFINITIONS` dan menambah cabang di `_dispatch_tool` |
| `server.py` | `app/mcp_server/` | Menambah tool MCP `list_my_loans` |

```python
elif name == "list_my_loans":
    MemberStatusInput.model_validate(parsed_json)
    # Pakai NIM sesi, bukan NIM dari model, agar pinjaman orang lain tidak terbaca.
    loans = [l for l in library_service.list_loans(state["nim"]) if l["status"] == "ACTIVE"]
    result = {"loans": loans, "total": len(loans)}
```

Fungsi `list_loans` sudah tersedia di `library_service.py`, tetapi belum bisa dipakai agen.

## Hasil Pengujian
Perintah: "Buku apa saja yang sedang saya pinjam?"

| Akun | Hasil | Langkah | Waktu |
|---|---|---|---|
| Raka Pratama (2301001) | 1 buku: AI Engineering (LN-7DF18E), jatuh tempo 3 Januari 2027 | 5 | 2,9 dtk |
| Bima Saputra (2301003) | Tidak ada pinjaman aktif | 5 | 2,3 dtk |

Pada kedua pengujian, agen memanggil `list_my_loans`.

![Akun 2301001](screenshots/pinjaman-2301001.png)
![Akun 2301003](screenshots/tanpa-pinjaman-2301003.png)

## Keterbatasan
- Tool MCP di `server.py` belum diuji lewat klien MCP.
- Pada server MCP, NIM berasal dari argumen klien, sehingga perlu autentikasi jika dipakai sungguhan.
