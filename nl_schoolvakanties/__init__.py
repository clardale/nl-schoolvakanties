"""Nederlandse schoolvakanties per regio (noord, midden, zuid), zonder afhankelijkheden."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta

from nl_schoolvakanties.data import VAKANTIES

REGIOS = ("noord", "midden", "zuid")

__all__ = ["REGIOS", "Vakantie", "vakanties", "is_vakantie", "volgende", "brugdag", "als_ics"]


@dataclass(frozen=True)
class Vakantie:
    naam: str
    regio: str
    eerste: date
    laatste: date  # inclusief

    def bevat(self, dag: date) -> bool:
        return self.eerste <= dag <= self.laatste


def _controleer(regio: str) -> str:
    if regio not in REGIOS:
        raise ValueError(f"onbekende regio {regio!r}; kies uit {', '.join(REGIOS)}")
    return regio


def vakanties(regio: str, jaar: int | None = None) -> list[Vakantie]:
    """Alle vakanties van een regio op volgorde van datum, eventueel alleen die beginnen in `jaar`."""
    _controleer(regio)
    lijst = [
        Vakantie(naam, regio, *per[regio])
        for vs in VAKANTIES.values()
        for naam, per in vs.items()
    ]
    lijst.sort(key=lambda v: v.eerste)
    return [v for v in lijst if jaar is None or v.eerste.year == jaar]


def is_vakantie(dag: date, regio: str) -> Vakantie | None:
    """De vakantie waarin `dag` valt, of None."""
    return next((v for v in vakanties(regio) if v.bevat(dag)), None)


def volgende(regio: str, vanaf: date | None = None) -> Vakantie | None:
    """De eerstvolgende vakantie die nog niet voorbij is (loopt er een, dan die)."""
    vanaf = vanaf or date.today()
    return next((v for v in vakanties(regio) if v.laatste >= vanaf), None)


def _pasen(jaar: int) -> date:
    a, b, c = jaar % 19, jaar // 100, jaar % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    j, k = c // 4, c % 4
    m = (a + 11 * h) // 319
    r = (2 * e + 2 * j - k - h + m + 32) % 7
    maand = (h - m + r + 90) // 25
    return date(jaar, maand, (h - m + r + maand + 19) % 32)


def brugdag(jaar: int) -> date:
    """De vrijdag na Hemelvaartsdag: de bekendste brugdag."""
    return _pasen(jaar) + timedelta(days=40)


def als_ics(regio: str) -> str:
    """Agenda (iCalendar) met alle vakanties van de regio, voor Google Agenda of Apple Agenda."""
    regels = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//clardale//nl-schoolvakanties//NL",
        f"X-WR-CALNAME:Schoolvakanties regio {regio}",
    ]
    for v in vakanties(regio):
        regels += [
            "BEGIN:VEVENT",
            f"UID:{v.naam.lower()}-{v.eerste:%Y%m%d}-{regio}@nl-schoolvakanties",
            f"DTSTAMP:{v.eerste:%Y%m%d}T000000Z",
            f"DTSTART;VALUE=DATE:{v.eerste:%Y%m%d}",
            f"DTEND;VALUE=DATE:{v.laatste + timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{v.naam} ({regio})",
            "END:VEVENT",
        ]
    regels.append("END:VCALENDAR")
    return "\r\n".join(regels) + "\r\n"
