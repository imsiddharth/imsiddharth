import json
import random
from pathlib import Path

# Keep the fetched GitHub data intact; add visual-only level-1 cells to a copy.
source = json.loads(Path("contributions.json").read_text(encoding="utf-8"))
visual = json.loads(json.dumps(source))
rng = random.Random("imsiddharth-green-pixel-wall")
fill_ratio = 0.68

empty = [
    day for week in visual["weeks"] for day in week["days"]
    if day["level"] == 0
]
for day in empty:
    if rng.random() < fill_ratio:
        day["level"] = 1
        # Keep count at zero: these are decorative pixels, not contributions.

Path("enhanced_contributions.json").write_text(
    json.dumps(visual, indent=2), encoding="utf-8"
)
filled = sum(
    1 for week in visual["weeks"] for day in week["days"]
    if day["level"] == 1 and day["count"] == 0
)
print(f"Added {filled} decorative green pixels; actual contribution data unchanged.")
