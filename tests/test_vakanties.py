from datetime import date

import pytest

from nl_schoolvakanties import REGIOS, als_ics, brugdag, is_vakantie, vakanties, volgende


def test_kerstvakantie_2026_is_overal_gelijk():
    for r in REGIOS:
        v = is_vakantie(date(2026, 12, 25), r)
        assert v and v.naam == "Kerstvakantie"
        assert (v.eerste, v.laatste) == (date(2026, 12, 19), date(2027, 1, 3))


def test_zomer_2027_verschilt_per_regio():
    assert is_vakantie(date(2027, 7, 12), "noord")
    assert is_vakantie(date(2027, 7, 12), "midden") is None
    assert is_vakantie(date(2027, 7, 12), "zuid") is None


def test_gewone_schooldag():
    assert is_vakantie(date(2027, 3, 10), "midden") is None


def test_volgende_vanaf_vandaag():
    v = volgende("zuid", date(2026, 12, 3))
    assert v.naam == "Kerstvakantie"
    assert volgende("zuid", date(2030, 12, 1)) is None


def test_aantal_en_volgorde():
    for r in REGIOS:
        lijst = vakanties(r)
        assert len(lijst) == 20
        assert [v.eerste for v in lijst] == sorted(v.eerste for v in lijst)
        assert all(v.eerste <= v.laatste for v in lijst)


def test_jaarfilter():
    assert [v.naam for v in vakanties("noord", 2027)][:2] == ["Voorjaarsvakantie", "Meivakantie"]


def test_brugdag():
    assert brugdag(2026) == date(2026, 5, 15)
    assert brugdag(2027) == date(2027, 5, 7)


def test_onbekende_regio():
    with pytest.raises(ValueError):
        vakanties("west")


def test_ics():
    tekst = als_ics("zuid")
    assert tekst.count("BEGIN:VEVENT") == 20
    assert "DTSTART;VALUE=DATE:20261219" in tekst and "DTEND;VALUE=DATE:20270104" in tekst
