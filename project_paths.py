import sys
from pathlib import Path
root = Path(__file__).resolve().parent
for name in ("Environment", "RL_Algorithms", "Ensemble", "GUI"):
    sys.path.insert(0, str(root / "Source_Code" / name))
sys.path.insert(0, str(root / "Source_Code"))
