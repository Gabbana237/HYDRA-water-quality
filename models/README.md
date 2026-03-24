# Pre-trained Model Weights

This directory contains pre-trained HYDRA model weights.

## Files

| File | Dataset | Description |
|------|---------|-------------|
| `hgt_d1.pt` | D1 (1,991 samples) | HGT encoder — best Embedding fusion |
| `hgt_d2.pt` | D2 (7,999 samples) | HGT encoder — best Stacking fusion |
| `hgt_d3.pt` | D3 (1,048,575 samples) | HGT encoder — best Embedding fusion |
| `xgb_d1.json` | D1 | XGBoost meta-learner |
| `xgb_d2.json` | D2 | XGBoost meta-learner |
| `xgb_d3.json` | D3 | XGBoost meta-learner |

## Loading a Model

```python
import torch
from torch_geometric.nn import HGTConv, Linear

# Load HGT weights
checkpoint = torch.load("models/hgt_d1.pt", map_location="cpu")
model.load_state_dict(checkpoint["model_state_dict"])
model.eval()

# Load XGBoost
import xgboost as xgb
bst = xgb.Booster()
bst.load_model("models/xgb_d1.json")
```

## Note

Model weights are not included in the repository due to file size.
They are available upon reasonable request from the corresponding
author: **mefirehamed936@gmail.com**
