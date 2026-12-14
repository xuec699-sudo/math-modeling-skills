import pandas as pd
from pathlib import Path
SKILL_ROOT = Path(__file__).resolve().parent.parent  # resolves to the skill root at runtime
df = pd.read_excel(SKILL_ROOT / "CUMCM_Workspace" / "data" / "soil_moisture.xlsx")
print("Columns:", list(df.columns[:5]))
print("First 5 rows:")
print(df.head())
print(f"Shape: {df.shape}")
