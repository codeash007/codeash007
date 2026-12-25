from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import re

now = datetime.now(ZoneInfo("Asia/Kolkata"))
time_label = now.strftime("%I:%M")
period = now.strftime("%p")
date_label = now.strftime("%d %b").upper()
clock_pattern = re.compile(
    r'(<text[^>]*font-size="22"[^>]*>)(\d{2}:\d{2})'
    r'(</text>\s*<text[^>]*font-size="10"[^>]*>)(AM|PM)'
    r'(</text>\s*<text[^>]*>one more commit)'
)
date_pattern = re.compile(r"(>)(?:\d{1,2} [A-Z]{3})(</text>)")
for filename in ("assets/adhd-hero-dark.svg", "assets/adhd-hero-light.svg"):
    path = Path(filename)
    text = path.read_text()
    updated, count = clock_pattern.subn(
        rf"\g<1>{time_label}\g<3>{period}\g<5>", text, count=1
    )
    if count != 1:
        raise SystemExit(f"Hero clock card not found in {filename}")
    updated, date_count = date_pattern.subn(rf"\g<1>{date_label}\g<2>", updated, count=1)
    if date_count != 1:
        raise SystemExit(f"Hero date label not found in {filename}")
    path.write_text(updated)
print(f"{date_label} {time_label} {period} IST")
