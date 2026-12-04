# printer-paper-tray-status-reporter

Report printer paper-tray levels from a CSV: EMPTY, LOW or OK, lowest first.

Sample input is included (sample-trays.csv).

## How to run

```sh
python3 main.py sample-trays.csv
```

## Example output

```
Paper tray status: 6 trays across 3 printers
Canon-Front-02 Tray 1 (A4): 0% - EMPTY
HP-Lab-01 Tray 1 (A4): 5% - LOW
Epson-Store-03 Tray 1 (A4): 15% - LOW
Canon-Front-02 Tray 2 (A4): 45% - OK
HP-Lab-01 Tray 2 (A3): 60% - OK
Epson-Store-03 Tray 2 (Letter): 80% - OK
3 tray(s) need refilling (EMPTY or LOW).
```

Standard library only. Run the tests with `python3 -m unittest discover`.
