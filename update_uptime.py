#!/usr/bin/env python3
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

# ponytail: fixed UTC+8 (PHT has no DST) skips tzdata; regex preserves SVG byte-for-byte
birth = date(2004, 10, 4)
today = datetime.now(timezone(timedelta(hours=8))).date()

y, m, d = today.year - birth.year, today.month - birth.month, today.day - birth.day
if d < 0:
    m -= 1
    d += (today.replace(day=1) - timedelta(days=1)).day
if m < 0:
    y -= 1
    m += 12

age = ", ".join(f"{n} {u}{'' if n == 1 else 's'}" for n, u in ((y, "year"), (m, "month"), (d, "day")))
dots = f" {'.' * max(1, 49 - len(age))} "

svg_path = Path(__file__).with_name("profile_fastfetch.svg")
svg = svg_path.read_text(encoding="utf-8")
svg = re.sub(r'(id="age_data_dots"[^>]*>)[^<]*', rf"\g<1>{dots}", svg, count=1)
svg = re.sub(r'(id="age_data"[^>]*>)[^<]*', rf"\g<1>{age}", svg, count=1)
svg_path.write_text(svg, encoding="utf-8")
