# western-cape-dam-analyser

A modular Python command-line application that analyzes historical water level data (2000–2026) across six major Western Cape dams.

## Features
- **Individual Dam Reports:** Calculates annual average water levels, overall averages, minimum/maximum recorded levels, and identifies the highest and lowest rainfall years.
- **Multi-Dam Comparison:** Compares statistics across all six dams (`Wemmershoek`, `Steenbras_Lower`, `Steenbras_Upper`, `Voelvlei`, `Theewaterskloof`, and `Berg_River`) in a single run.
- **Resilient CSV Parsing:** Safely handles missing or non-numeric entries without crashing.

## How to Run
Ensure `Analyser.py` and `Dam_Levels_from_2000.csv` are in the same directory, then run:
```bash
python Analyser.py
