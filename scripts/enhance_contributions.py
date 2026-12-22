import json
import random
from pathlib import Path

# Preserve the real contribution payload. Only the visual copy is modified.
source = json.loads(Path("contributions.json").read_text(encoding="utf-8"))
visual = json.loads(json.dumps(source))
rng = random.Random("imsiddharth-green-pixel-wall-v2")

# Dense wall: fill most inactive cells and give decorative cells maximum
# health so they remain visible for longer during the animation.
fill_ratio = 0.88
decorative_level = 4

empty = [
    day for week in visual["weeks"] for day in week["days"]
    if day["level"] == 0
]
for day in empty:
    if rng.random() < fill_ratio:
        day["level"] = decorative_level
        # Count remains zero: decorative pixels are not contributions.

Path("enhanced_contributions.json").write_text(
    json.dumps(visual, indent=2), encoding="utf-8"
)
filled = sum(
    1 for week in visual["weeks"] for day in week["days"]
    if day["level"] == decorative_level and day["count"] == 0
)
print(
    f"Added {filled} durable decorative green pixels "
    f"({fill_ratio:.0%} fill target, level {decorative_level}); "
    "actual contribution counts remain unchanged."
)
