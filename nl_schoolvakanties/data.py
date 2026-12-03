"""Schoolvakanties per regio, overgetypt uit Rijksoverheid (schooljaren 2026-2027 t/m 2029-2030)."""

from datetime import date

# schooljaar -> vakantie -> {regio: (eerste dag, laatste dag)}
VAKANTIES = {
    "2026-2027": {
        "Herfstvakantie": {
            "noord": (date(2026, 10, 10), date(2026, 10, 18)),
            "midden": (date(2026, 10, 17), date(2026, 10, 25)),
            "zuid": (date(2026, 10, 17), date(2026, 10, 25)),
        },
        "Kerstvakantie": {
            "noord": (date(2026, 12, 19), date(2027, 1, 3)),
            "midden": (date(2026, 12, 19), date(2027, 1, 3)),
            "zuid": (date(2026, 12, 19), date(2027, 1, 3)),
        },
        "Voorjaarsvakantie": {
            "noord": (date(2027, 2, 20), date(2027, 2, 28)),
            "midden": (date(2027, 2, 20), date(2027, 2, 28)),
            "zuid": (date(2027, 2, 13), date(2027, 2, 21)),
        },
        "Meivakantie": {
            "noord": (date(2027, 4, 24), date(2027, 5, 2)),
            "midden": (date(2027, 4, 24), date(2027, 5, 2)),
            "zuid": (date(2027, 4, 24), date(2027, 5, 2)),
        },
        "Zomervakantie": {
            "noord": (date(2027, 7, 10), date(2027, 8, 22)),
            "midden": (date(2027, 7, 17), date(2027, 8, 29)),
            "zuid": (date(2027, 7, 24), date(2027, 9, 5)),
        },
    },
    "2027-2028": {
        "Herfstvakantie": {
            "noord": (date(2027, 10, 16), date(2027, 10, 24)),
            "midden": (date(2027, 10, 16), date(2027, 10, 24)),
            "zuid": (date(2027, 10, 23), date(2027, 10, 31)),
        },
        "Kerstvakantie": {
            "noord": (date(2027, 12, 25), date(2028, 1, 9)),
            "midden": (date(2027, 12, 25), date(2028, 1, 9)),
            "zuid": (date(2027, 12, 25), date(2028, 1, 9)),
        },
        "Voorjaarsvakantie": {
            "noord": (date(2028, 2, 19), date(2028, 2, 27)),
            "midden": (date(2028, 2, 26), date(2028, 3, 5)),
            "zuid": (date(2028, 2, 26), date(2028, 3, 5)),
        },
        "Meivakantie": {
            "noord": (date(2028, 4, 29), date(2028, 5, 7)),
            "midden": (date(2028, 4, 29), date(2028, 5, 7)),
            "zuid": (date(2028, 4, 29), date(2028, 5, 7)),
        },
        "Zomervakantie": {
            "noord": (date(2028, 7, 15), date(2028, 8, 27)),
            "midden": (date(2028, 7, 8), date(2028, 8, 20)),
            "zuid": (date(2028, 7, 22), date(2028, 9, 3)),
        },
    },
    "2028-2029": {
        "Herfstvakantie": {
            "noord": (date(2028, 10, 14), date(2028, 10, 22)),
            "midden": (date(2028, 10, 21), date(2028, 10, 29)),
            "zuid": (date(2028, 10, 21), date(2028, 10, 29)),
        },
        "Kerstvakantie": {
            "noord": (date(2028, 12, 23), date(2029, 1, 7)),
            "midden": (date(2028, 12, 23), date(2029, 1, 7)),
            "zuid": (date(2028, 12, 23), date(2029, 1, 7)),
        },
        "Voorjaarsvakantie": {
            "noord": (date(2029, 2, 17), date(2029, 2, 25)),
            "midden": (date(2029, 2, 17), date(2029, 2, 25)),
            "zuid": (date(2029, 2, 10), date(2029, 2, 18)),
        },
        "Meivakantie": {
            "noord": (date(2029, 4, 28), date(2029, 5, 6)),
            "midden": (date(2029, 4, 28), date(2029, 5, 6)),
            "zuid": (date(2029, 4, 28), date(2029, 5, 6)),
        },
        "Zomervakantie": {
            "noord": (date(2029, 7, 21), date(2029, 9, 2)),
            "midden": (date(2029, 7, 7), date(2029, 8, 19)),
            "zuid": (date(2029, 7, 14), date(2029, 8, 26)),
        },
    },
    "2029-2030": {
        "Herfstvakantie": {
            "noord": (date(2029, 10, 20), date(2029, 10, 28)),
            "midden": (date(2029, 10, 20), date(2029, 10, 28)),
            "zuid": (date(2029, 10, 13), date(2029, 10, 21)),
        },
        "Kerstvakantie": {
            "noord": (date(2029, 12, 22), date(2030, 1, 6)),
            "midden": (date(2029, 12, 22), date(2030, 1, 6)),
            "zuid": (date(2029, 12, 22), date(2030, 1, 6)),
        },
        "Voorjaarsvakantie": {
            "noord": (date(2030, 2, 16), date(2030, 2, 24)),
            "midden": (date(2030, 2, 23), date(2030, 3, 3)),
            "zuid": (date(2030, 2, 23), date(2030, 3, 3)),
        },
        "Meivakantie": {
            "noord": (date(2030, 4, 27), date(2030, 5, 5)),
            "midden": (date(2030, 4, 27), date(2030, 5, 5)),
            "zuid": (date(2030, 4, 27), date(2030, 5, 5)),
        },
        "Zomervakantie": {
            "noord": (date(2030, 7, 20), date(2030, 9, 1)),
            "midden": (date(2030, 7, 13), date(2030, 8, 25)),
            "zuid": (date(2030, 7, 6), date(2030, 8, 18)),
        },
    },
}
