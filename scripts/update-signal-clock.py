from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import re

now = datetime.now(ZoneInfo("Asia/Kolkata"))
label = f"{now:%a}".upper() + f" · {now:%d %b}".upper() + f" · {now:%I:%M %p}"
# Keep the original Signal layout; only replace its current marker text.
pattern = re.compile(r">(?:NOW|[A-Z]{3} · \d{2} [A-Z]{3} · \d{2}:\d{2} (?:AM|PM))</text>")
for filename in ("assets/adhd-signal-clean.svg", "assets/adhd-signal-clean-light.svg"):
    path = Path(filename)
    text = path.read_text()
    updated, count = pattern.subn(f">{label}</text>", text, count=1)
    if count != 1:
        raise SystemExit(f"Signal clock marker not found exactly once in {filename}")
    path.write_text(updated)
print(label)
