from datetime import date, timedelta

import pytest

from app.agent.guardrails import validate_booking_date

TODAY = date(2026, 12, 27)


@pytest.mark.parametrize("offset", [0, 1, 7])
def test_tanggal_diterima(offset):
    assert validate_booking_date((TODAY + timedelta(days=offset)).isoformat(), TODAY) == ""


@pytest.mark.parametrize("offset", [-1, 8, 30])
def test_tanggal_ditolak(offset):
    assert validate_booking_date((TODAY + timedelta(days=offset)).isoformat(), TODAY) != ""


def test_format_salah():
    assert validate_booking_date("besok", TODAY) != ""
