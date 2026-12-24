from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import re

now = datetime.now(ZoneInfo("Asia/Kolkata"))
time_label = now.strftime("%I:%M")
period = now.strftime("%p")
clock_pattern = re.compile(r"(>)(\d{2}:\d{2})(</text>)")
period_pattern = re.compile(r"(>)(?:AM|PM)(</text>)")
for filename in ("assets/adhd-hero-dark.svg", "assets/adhd-hero-light.svg"):
    path = Path(filename)
    text = path.read_text()
    updated, count = clock_pattern.subn(rf"\g<1>{time_label}\g<3>", text, count=1)
    if count != 1:
        raise SystemExit(f"Hero clock not found in {filename}")
    updated, count = period_pattern.subn(rf"\g<1>{period}\g<2>", updated, count=1)
    if count != 1:
        raise SystemExit(f"Hero AM/PM marker not found in {filename}")
    path.write_text(updated)
print(f"{time_label} {period} IST")
