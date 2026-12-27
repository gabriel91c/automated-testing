# Automated Testing

Am scris șapte teste Pytest pentru a verifica operații numerice, citirea unei configurații și comportamentul unui exemplu cu logging.

```mermaid
flowchart LR
    A["Fixturi"] --> B["Cazuri parametrizate"] --> C["Verificări"] --> D["Raport Pytest"]
```

**7 teste trecute** · 2 teste cu fixturi, 3 cazuri parametrizate, 1 test cu fișier simulat și 1 test cu logging.

## Detalii

O fixtură furnizează lista de numere. Parametrizarea verifică trei perechi de valori, iar `mock_open` simulează citirea fișierului JSON.

Într-un mediu virtual Python 3.12, din directorul proiectului, rulează

```sh
python -m pip install -r requirements.txt
python -m pytest -v
```
