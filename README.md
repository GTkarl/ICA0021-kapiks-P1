# ICA0021 —  Karl Kevin Piksööt / kapiks

**Aine:** ICA0021 Skriptimiskeeled
**Projekt:** P1
**Repository:** ICA0021-Skriptimiskeeled/ICA0021-kapiks-P1

## Projekt: ZIP-varundusskript, mis loob etteantud kaustast ZIP-faili ja toetab `zip.ignore` filtreid.

## Kiirjuhend

```bash
git clone https://github.com/ICA0021-Skriptimiskeeled/ICA0021-kapiks-P1.git
cd ICA0021-kapiks-P1
src/zipper.py --source ./my_project
src/zipper.py --source <directory to zip> --name <custom name>
src/zipper.py --source <directoryto zip> --dry-run <shows what it will do>
```

## Funktsionaalsus

- Loob ZIP-varukoopia kaustast (`--source`).
- Toetab valikulist nime (`--name mybackup`), mille korral väljund on `mybackup.zip`.
- Kui `--name` puudub, väljundnimi on:
  - `backup_<kaustanimi>_YYYY-MM-DD_HH-MM.zip`
- ZIP salvestatakse **praegusesse töökausta**.
- Toetab `zip.ignore` filtreid:
  - Kui `zip.ignore` on juba olemas, kasutatakse olemasolevaid mustreid (muutma peab tegema manuaalselt vim zip.ignore).
  - Kui puudub ja skript teeb interaktiivselt, küsitakse kasutajalt, kas fail luua.
  - Kasutaja saab filtreerimise luues vahele jätta (skip).
  - Kui jooksutatakse mitteinteraktiivselt, prompt jäetakse vahele.
- `zip.ignore` faili ennast ZIP-i ei lisata.
- `--dry-run` näitab mida praegused filtrid teeksid kui zippida

## Sisend

- Kohustuslik:
  - `--source ./my_project`
- Valikuline:
  - `--name mybackup`
- Kuiv jooksutus:
  - `--dry-run`

## `zip.ignore` formaat

- Üks muster rea kohta
- Tühjad read ignoreeritakse
- `#`-ga algavad read on kommentaarid

Näited:

```text
*.tmp
node_modules/
__pycache__/
secret.txt
build/**
.txt
```

## Väljund

Terminalis kuvatakse:

- mitu faili lisati
- mitu faili jäeti vahele
- loodud ZIP-faili nimi
- faili lõpp-suurus baitides

## Näited

### Tavaline kasutus

```bash
python3 zipper.py --source ./my_project
```
### Kohandatud ZIP nimi

```bash
python3 zipper.py --source ./my_project --name mybackup
```

### Dry-run

```bash
python3 zipper.py --source ./my_project --dry-run
```

### `zip.ignore` olemas

Kui kaustas on `zip.ignore`, siis vastavad failid/kaustad jäetakse ZIP-ist välja.

### `zip.ignore` puudub

Skript võib küsida:

```text
Create zip.ignore now? [y/N/s(skip)]:
```

- `y` → loob faili ja lubab filtrid sisestada
- Enter / `n` / `s` → jätkab ilma filtriteta


## Välised viited

- `argparse` dokumentatsioon: https://docs.python.org/3/library/argparse.html
- `zipfile` dokumentatsioon: https://docs.python.org/3/library/zipfile.html
- `fnmatch` dokumentatsioon: https://docs.python.org/3/library/fnmatch.html

## Staatus/TODO

- viimased touch uppid veel 