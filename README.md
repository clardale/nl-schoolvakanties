# nl-schoolvakanties

De Nederlandse schoolvakanties per regio (noord, midden, zuid) van schooljaar 2026-2027 tot en met 2029-2030, als Python zonder afhankelijkheden. Gegevens overgetypt uit de [overzichten van Rijksoverheid](https://www.rijksoverheid.nl/onderwerpen/schoolvakanties/overzicht-schoolvakanties-per-schooljaar).

```python
from datetime import date
from nl_schoolvakanties import is_vakantie, volgende, vakanties, brugdag, als_ics

is_vakantie(date(2026, 12, 25), "zuid")   # Vakantie(naam='Kerstvakantie', ...)
volgende("noord")                          # eerstvolgende (of lopende) vakantie
vakanties("midden", 2027)                  # alle vakanties die in 2027 beginnen
brugdag(2027)                              # 2027-05-07, de vrijdag na Hemelvaart
open("zuid.ics", "w").write(als_ics("zuid"))  # agenda voor Google/Apple Agenda
```

Installeren: `pip install git+https://github.com/clardale/nl-schoolvakanties`

Liever een overzicht in de browser of een agenda om te abonneren? Zie [Schoolvakanties 2026 tot 2030](https://zzp.clardale.com/schoolvakanties) (per regio, met `.ics`).

Als dataset (csv, met de feestdagen erbij): [Hugging Face](https://huggingface.co/datasets/clardale/nl-feestdagen-schoolvakanties) en [Kaggle](https://www.kaggle.com/datasets/clardale/nl-feestdagen-schoolvakanties) (CC0).

Licentie: MIT.

## Agenda abonneren en JSON

Abonneer in Google Agenda, Apple Agenda of Outlook op een van deze adressen:
[noord](https://raw.githubusercontent.com/clardale/nl-schoolvakanties/main/data/noord.ics),
[midden](https://raw.githubusercontent.com/clardale/nl-schoolvakanties/main/data/midden.ics),
[zuid](https://raw.githubusercontent.com/clardale/nl-schoolvakanties/main/data/zuid.ics).
Alles als JSON (`schooljaar -> vakantie -> regio -> {van, tot}`): [`data/schoolvakanties.json`](data/schoolvakanties.json).
