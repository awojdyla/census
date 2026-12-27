"""Download the full Census Vintage 2025 monthly files (14 CSVs, about 4 MB).

Usage: python census_data/download_vintage2025.py
census_2026.ipynb uses these files automatically once they are here.
"""
from pathlib import Path
from urllib.request import Request, urlopen

BASE = ("https://www2.census.gov/programs-surveys/popest/datasets/"
        "2020-2025/national/asrh/")

if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    for i in range(1, 15):
        name = f"nc-est2025-alldata-r-file{i:02d}.csv"
        request = Request(BASE + name, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(request, timeout=60) as response:
            (here / name).write_bytes(response.read())
        print("saved", name)
