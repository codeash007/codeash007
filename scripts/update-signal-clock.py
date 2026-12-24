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
    anchor = text.find("one more commit")
    if anchor < 0:
        raise SystemExit(f"Hero clock card anchor not found in {filename}")
    matches = list(clock_pattern.finditer(text[:anchor]))
    if not matches:
        raise SystemExit(f"Hero clock not found in {filename}")
    clock_match = matches[-1]
    updated = text[:clock_match.start()] + f">{time_label}</text>" + text[clock_match.end():]
    period_matches = list(period_pattern.finditer(updated))
    if not period_matches:
        raise SystemExit(f"Hero AM/PM marker not found in {filename}")
    period_match = period_matches[-1]
    updated = updated[:period_match.start()] + f">{period}</text>" + updated[period_match.end():]
    path.write_text(updated)
print(f"{time_label} {period} IST")
