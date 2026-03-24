# HYDRA: Hybrid Yields from Deep Representations and Attention

> **An Explainable Graph-Boosting Framework for Water Quality Prediction**

[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.1%2B-orange.svg)](https://pytorch.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Official implementation of the paper:

> **HYDRA: Hybrid Yields from Deep Representations and Attention — An Explainable Graph-Boosting Framework for Water Quality Prediction**  
> Hamed K. M. Mounchikpou, Alain B. Bomgni, Hafiz M. Ali, David G. Zanfack, Waleed Ejaz, Clémentin Tayou D., Etienne G. Zohim  
> *Submitted to Springer — [Journal Name], 2026*

---

## Overview

HYDRA is a hybrid framework that combines:
- A **Heterogeneous Graph Transformer (HGT)** encoder that models water quality parameters as an ontology-informed graph
- An **XGBoost** meta-learner trained on the resulting graph embeddings
- A **three-modality XAI consensus** (SHAP + LIME + Gradient×Input) for interpretable predictions

Evaluated on **3 benchmark datasets** ranging from 1,991 to 1,048,575 samples, achieving up to **99.75% accuracy** and **100% recall** on the D1 benchmark.

---

## Repository Structure

```
HYDRA/
├── notebooks/
│   ├── HYDRA_D1_1991.ipynb       # D1 — 1,991 samples (Indian water quality)
│   ├── HYDRA_D2_7999.ipynb       # D2 — 7,999 samples (multi-contaminant)
│   └── HYDRA_D3_1M.ipynb         # D3 — 1,048,575 samples (large-scale)
├── data/
│   └── download_datasets.py      # Script to download datasets from Kaggle
├── models/
│   └── README.md                 # Instructions for loading trained weights
├── scripts/
│   └── install_pyg.sh            # PyTorch Geometric installation helper
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Datasets

| ID | Samples | Features | Source |
|----|---------|----------|--------|
| D1 | 1,991   | 9        | [Kaggle — Indian Water Quality Data](https://www.kaggle.com/datasets/anbarivan/indian-water-quality-data) |
| D2 | 7,999   | 20       | [Kaggle — Water Quality Prediction](https://www.kaggle.com/datasets/vanthanadevi08/water-quality-prediction) |
| D3 | 1,048,575 | 21    | [Kaggle — Water Quality (1M)](https://www.kaggle.com/datasets/mssmartypants/water-quality) |

Download automatically:
```bash
python data/download_datasets.py
```
*(requires a Kaggle API key — see `data/download_datasets.py` for instructions)*

---

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/HYDRA-water-quality.git
cd HYDRA-water-quality
```

### 2. Create a virtual environment
```bash
python3.12 -m venv .venv
source .venv/bin/activate        # Linux / macOS
# .venv\Scripts\activate         # Windows
```

### 3. Install dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Install PyTorch Geometric (CPU)
```bash
bash scripts/install_pyg.sh
```

For GPU support, see `scripts/install_pyg.sh` for CUDA instructions.

---

## Reproducibility

Open and run each notebook in order:

```bash
jupyter notebook notebooks/HYDRA_D1_1991.ipynb   # ~5 min on CPU
jupyter notebook notebooks/HYDRA_D2_7999.ipynb   # ~25 min on CPU
jupyter notebook notebooks/HYDRA_D3_1M.ipynb     # ~3 h on CPU
```

Each notebook is self-contained and covers:
1. Data loading & preprocessing
2. Heterogeneous graph construction
3. HGT encoder training
4. XGBoost meta-learner with Bayesian optimisation (Optuna)
5. Full evaluation (Accuracy, F1, AUC-ROC, MCC)
6. Three-modality XAI analysis (SHAP, LIME, Gradient×Input)

---

## Hardware Requirements

| Component | Minimum | Used in paper |
|-----------|---------|---------------|
| CPU       | 8 cores | Intel Xeon Gold 6248R |
| RAM       | 8 GB    | 16 GB |
| GPU       | Optional (CPU-only training supported) | None (CPU-only) |
| Storage   | 2 GB    | — |

> **Note:** All experiments in the paper were conducted on **CPU only** (no GPU acceleration). GPU training would reduce D3 training time by an estimated 5–10×.

---

## Results Summary

| Dataset | N | HYDRA Variant | Accuracy | F1 | AUC-ROC |
|---------|---|---------------|----------|----|---------|
| D1 | 1,991 | Embedding | **99.75%** | **99.86%** | **0.9997** |
| D2 | 7,999 | Stacking  | **97.92%** | **97.89%** | **0.9840** |
| D3 | 1,048,575 | Embedding | **87.63%** | **88.35%** | **0.9260** |

---

## Citation

If you use HYDRA in your research, please cite:

```bibtex
@article{mounchikpou2026hydra,
  author  = {Mounchikpou, Hamed K.\,M. and Bomgni, Alain B. and
             Ali, Hafiz M. and Zanfack, David G. and
             Ejaz, Waleed and Tayou~D., Cl{\'e}mentin and
             Zohim, Etienne G.},
  title   = {{HYDRA}: Hybrid Yields from Deep Representations and
             Attention --- An Explainable Graph-Boosting Framework
             for Water Quality Prediction},
  journal = {[Journal Name]},
  year    = {2026},
  note    = {Submitted}
}
```

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
