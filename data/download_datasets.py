#!/usr/bin/env python3
"""
download_datasets.py
────────────────────
Downloads the three HYDRA benchmark datasets from Kaggle.

Prerequisites
─────────────
1. Install the Kaggle CLI:
       pip install kaggle

2. Create a Kaggle API token:
   - Go to https://www.kaggle.com/settings → API → "Create New Token"
   - Save the downloaded kaggle.json to ~/.kaggle/kaggle.json
   - chmod 600 ~/.kaggle/kaggle.json

3. Run this script:
       python data/download_datasets.py

The datasets will be downloaded and extracted to data/raw/.
"""

import os
import subprocess
import sys
import zipfile
from pathlib import Path

# ── Dataset definitions ───────────────────────────────────────────────────────
DATASETS = [
    {
        "name":    "D1 — Indian Water Quality (1,991 samples)",
        "handle":  "anbarivan/indian-water-quality-data",
        "outdir":  "D1_1991",
        "url":     "https://www.kaggle.com/datasets/anbarivan/indian-water-quality-data",
    },
    {
        "name":    "D2 — Water Quality Prediction (7,999 samples)",
        "handle":  "vanthanadevi08/water-quality-prediction",
        "outdir":  "D2_7999",
        "url":     "https://www.kaggle.com/datasets/vanthanadevi08/water-quality-prediction",
    },
    {
        "name":    "D3 — Water Quality 1M (1,048,575 samples)",
        "handle":  "mssmartypants/water-quality",
        "outdir":  "D3_1M",
        "url":     "https://www.kaggle.com/datasets/mssmartypants/water-quality",
    },
]

RAW_DIR = Path(__file__).parent / "raw"


def check_kaggle():
    """Check that the kaggle CLI is installed and authenticated."""
    try:
        subprocess.run(["kaggle", "--version"], check=True,
                       capture_output=True)
    except FileNotFoundError:
        print("❌ Kaggle CLI not found. Install it with: pip install kaggle")
        sys.exit(1)

    token_path = Path.home() / ".kaggle" / "kaggle.json"
    if not token_path.exists():
        print(f"❌ Kaggle API token not found at {token_path}")
        print("   Create one at https://www.kaggle.com/settings → API")
        sys.exit(1)

    print("✅ Kaggle CLI ready\n")


def download_dataset(handle: str, outdir: str) -> Path:
    """Download and extract a Kaggle dataset."""
    dest = RAW_DIR / outdir
    dest.mkdir(parents=True, exist_ok=True)

    print(f"  Downloading {handle} …")
    result = subprocess.run(
        ["kaggle", "datasets", "download", "-d", handle,
         "-p", str(dest), "--unzip"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"  ❌ Error: {result.stderr.strip()}")
    else:
        print(f"  ✅ Saved to {dest}")
    return dest


def main():
    check_kaggle()
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("  HYDRA — Dataset Download")
    print("=" * 60 + "\n")

    for ds in DATASETS:
        print(f"📦 {ds['name']}")
        print(f"   URL: {ds['url']}")
        download_dataset(ds["handle"], ds["outdir"])
        print()

    print("=" * 60)
    print(f"✅ All datasets downloaded to: {RAW_DIR.resolve()}")
    print("=" * 60)
    print("\nExpected structure:")
    print("  data/raw/D1_1991/    ← CSV file(s) for D1")
    print("  data/raw/D2_7999/    ← CSV file(s) for D2")
    print("  data/raw/D3_1M/      ← CSV file(s) for D3")
    print("\nUpdate the DATA_PATH variable in each notebook accordingly.")


if __name__ == "__main__":
    main()
