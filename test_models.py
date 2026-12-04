
import joblib
from pathlib import Path

folder = Path("models")

for filename in ["standard_scaler", "kmeans_model"]:
    path = folder / filename

    print("\nTesting:", filename)
    print("Exists:", path.exists())
    print("Size:", path.stat().st_size if path.exists() else "Missing")

    try:
        obj = joblib.load(path)
        print("SUCCESS:", type(obj))
    except Exception as e:
        print("FAILED:", type(e).__name__, str(e))
