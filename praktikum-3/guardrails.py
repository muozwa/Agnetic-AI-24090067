from datetime import date, timedelta

from app.config import get_settings

MAX_BOOKING_DAYS_AHEAD = 7


def validate_booking_date(booking_date: str, today: date | None = None) -> str:
    """Mengembalikan pesan penolakan, atau string kosong bila tanggal valid."""
    today = today or date.today()
    try:
        target = date.fromisoformat(booking_date)
    except ValueError:
        return f"Format tanggal '{booking_date}' tidak valid, gunakan YYYY-MM-DD."
    if target < today:
        return "Tanggal booking sudah lewat."
    if target > today + timedelta(days=MAX_BOOKING_DAYS_AHEAD):
        return f"Booking maksimal {MAX_BOOKING_DAYS_AHEAD} hari ke depan."
    return ""


def evaluate_borrow_guardrail(member: dict, book: dict) -> tuple[bool, str]:
    """Mengembalikan (perlu_approval, alasan)."""
    settings = get_settings()
    if member["fine_amount"] > settings.max_fine_auto_allow:
        return (
            True,
            f"Anggota {member['name']} ({member['nim']}) memiliki tunggakan denda Rp{member['fine_amount']:,}. Sesuai kebijakan, wajib persetujuan Pustakawan.",
        )
    if member.get("active_loans_count", 0) >= 3:
        return (
            True,
            f"Kuota pinjam anggota {member['name']} sudah mencapai batas maksimal 3 buku.",
        )
    return (False, "")


def evaluate_booking_guardrail(member: dict, start_hour: int, end_hour: int) -> tuple[bool, str]:
    """Mengembalikan (perlu_approval, alasan)."""
    settings = get_settings()
    duration = end_hour - start_hour
    reasons: list[str] = []
    if duration > settings.max_room_duration_hours:
        reasons.append(
            f"Durasi booking ({duration} jam) melebihi batas otomatis {int(settings.max_room_duration_hours)} jam."
        )
    if member["fine_amount"] > settings.max_fine_auto_allow:
        reasons.append(
            f"Anggota memiliki tunggakan denda Rp{member['fine_amount']:,}."
        )
    if reasons:
        return (True, " ".join(reasons) + " Wajib persetujuan Pustakawan (HITL).")
    return (False, "")
