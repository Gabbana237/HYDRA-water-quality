#!/usr/bin/env bash
# ══════════════════════════════════════════════════════════════════
#  install_pyg.sh — PyTorch Geometric installation helper
#  Detects the installed PyTorch version and installs the matching
#  PyG build (CPU or CUDA).
# ══════════════════════════════════════════════════════════════════

set -e

echo "══════════════════════════════════════════════════"
echo "  HYDRA — PyTorch Geometric installation"
echo "══════════════════════════════════════════════════"

# Detect torch version
TORCH_VERSION=$(python3 -c "import torch; print(torch.__version__.split('+')[0])")
echo "  Detected PyTorch: $TORCH_VERSION"

# Detect CUDA availability
CUDA_AVAIL=$(python3 -c "import torch; print(torch.cuda.is_available())")

if [ "$CUDA_AVAIL" = "True" ]; then
    CUDA_VERSION=$(python3 -c "import torch; print(torch.version.cuda.replace('.','')[:3])")
    SUFFIX="cu${CUDA_VERSION}"
    echo "  CUDA detected: ${CUDA_VERSION} → installing GPU build"
else
    SUFFIX="cpu"
    echo "  No CUDA detected → installing CPU build"
fi

PYG_URL="https://data.pyg.org/whl/torch-${TORCH_VERSION}+${SUFFIX}.html"
echo "  PyG wheel URL: $PYG_URL"
echo ""

# Install torch-geometric
pip install torch-geometric -q

# Install optional dependencies (scatter, sparse) from PyG CDN
pip install torch-scatter torch-sparse -f "$PYG_URL" -q

echo ""
echo "✅ PyTorch Geometric installed successfully"
echo ""
python3 -c "
import torch_geometric
print(f'  torch-geometric: {torch_geometric.__version__}')
import torch
print(f'  torch: {torch.__version__}')
"
