# Teise tudengi hindamise juhend

- Klooni repo.
- Soovi korral loo virtuaalkeskkond.

## Põhifunktsiooni kontroll
Käivita skript olemasoleva kaustaga:
```bash
src/zipper.py --source ./my_project
```
Valikulise nimega:
```bash
src/zipper.py --source ./my_project --name mybackup
```
Dry-run eelvaade (ZIP-i ei looda):
```bash
src/zipper.py --source ./my_project --dry-run
```

## zip.ignore käitumise kontroll
- Kui `./my_project/zip.ignore` eksisteerib, kontrolli et mustritele vastavad failid ZIP-i ei lähe.
- Kui `zip.ignore` puudub, kontrolli interaktiivset prompti:
  - `y` loob faili,
  - Enter / `n` / `s` jätab filtrid vahele.
- Dry-run ajal kontrolli, et `zip.ignore` prompt ei tekita kõrvalefekte ja ZIP-i ei looda.

## Kvaliteedikontroll
```bash
python3 -m py_compile src/zipper.py src/zip.ignore.py
```

## Panustamine
- Tee issue kui leiad vea, või simple PR parandusega (branch: fix/).
- Reviewer kirjeldab run-logis, mis testid jooksis (attach).