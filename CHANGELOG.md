# CHANGELOG

## 0.1 – 2026-03-16
- Esialgne upload: README, METADATA, config.example

## 0.1,5 - 2026-03-16
- README Parandus

## 0.2.0 - 2026-03-24
- Tehtud src kaust kuhu tuleb projecti neli osa sisse
- Tehtud fail `zipper.py` kuhu tuleb zipimis script
- Parandatud veel README ja METADATA

## 0.2.1 - 2026-03-24
- Valims tehtud `zipper.py` (peaks töötama õigesti)
- Lisatud `--source` (kohustuslik) ja `--name` (valikuline).
- Vaikimisi ZIP-nimi: `backup_<kaust>_YYYY-MM-DD_HH-MM.zip`.
- Muudatused README, CHANGELOG, CONTRIBUTING ja METADATA vastavalt uute teadmistega.

## 0.3.0 - 2026-03-25
- Lisatud `zip.ignore` läbi `zip.ignore.py`:
  - interaktiivne `zip.ignore` loomine,
  - võimalik filtreerida ning vahele jätta (skip),
  - mustrite tugi: kaustad (`name/`), laiendid (`.ext`), exact, wildcard.
- `zip.ignore` faili ennast ZIP-i ei lisata.
- Edukalt implementeeritud `zip.ignore.py` kasutus `zipper.py`.
- Muudatused README, CHANGELOG, CONTRIBUTING ja METADATA uute teadmistega.

## 0.3.1 - 2026-03-26
- Lisasin väikese vastlamuna
- Scrip on ka nüüd executible

## 0.4.0 - 2026-03-26
- Lisatud `--dry-run` tugi `zipper.py`-s:
  - näitab kui palju faile lisataks,
  - näitab kui palju faile jäetaks vahele,
  - ZIP faili dry-run käigus ei looda.
- Refaktoreeritud failide kogumise loogika funktsiooni `collect_files(...)` alla.
- Uuendatud README, METADATA ja CONTRIBUTING kuivjooksu (dry-run) käitumisega kooskõlla.

## 0.5.0 - 2026-03-27
- Muudatused README(viited), METADATA
- Viimased muudatused 