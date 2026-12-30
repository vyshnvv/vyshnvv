"""Career timeline. Edit JOBS / COLLEGE, run: python timeline.py"""
import re
from datetime import date
from html import escape

# fonts are copied from the ID card so both match
CARD = "id-card-readme.svg"
# ink, muted text, line, past dot
THEMES = {"light": ("#15171a", "#454a52", "#d5d8dc", "#8d939b"),
          "dark": ("#f0f6fc", "#9198a1", "#3d444d", "#656c76")}

# (start, end or "now", role, company), newest first
JOBS = [
    ("2026-03", "now", "IT Executive", "Nikshan Electronics"),
    ("2025-10", "2026-03", "IT Technician Trainee", "Koyili Hospital"),
]
COLLEGE = ("2021 to 2025", "B.Tech CSE", "Vimal Jyothi Engineering College")

def months(start, end, today):
    y, m = (today.year, today.month) if end == "now" else map(int, end.split("-"))
    return max((y - int(start[:4])) * 12 + m - int(start[5:]), 1)

def duration(n):
    y, m = divmod(n, 12)
    return " ".join(f"{v} {u}{'s' * (v > 1)}" for v, u in ((y, "year"), (m, "month")) if v)

def month_name(s):
    return "now" if s == "now" else date(int(s[:4]), int(s[5:]), 1).strftime("%b %Y")

def render(today, theme):
    ink, muted, line, past = THEMES[theme]
    with open(CARD, encoding="utf-8") as f:
        fonts = "\n".join(re.findall(r"@font-face\{[^}]*\}", f.read()))
    assert fonts, f"no embedded fonts in {CARD}"
    rows = [(f"{month_name(s)} to {month_name(e)}, {duration(months(s, e, today))}", r, o) for s, e, r, o in JOBS]
    rows.append(COLLEGE)
    y, marks, labels = 68, [], []
    for i, (when, role, org) in enumerate(rows):
        marks.append(f'<circle cx="76" cy="{y}" r="5" fill="{"#e0444a" if i == 0 else past}"/>')
        labels.append(f'<text class="role" x="94" y="{y+5}">{escape(role)}</text><text class="sub" x="94" y="{y+25}">{escape(org)}</text>'
                      f'<text class="sub" x="94" y="{y+43}">{escape(when)}</text>')
        y += 80
    last, height = y - 80, y - 8
    label = escape("Career, newest first: " + "; ".join(f"{r[1]}, {r[2]}" for r in rows))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {height}" width="360" height="{height}" role="img" aria-label="{label}">
<style>
{fonts}
svg{{font-family:"Segoe UI",CardSans,sans-serif}}
.head{{font-size:16px;font-weight:600;fill:{ink}}}
.role{{font-size:16px;font-weight:600;fill:{ink}}}
.sub{{font-size:12px;fill:{muted}}}
.packet{{animation:tx 3s linear infinite}}
@keyframes tx{{from{{transform:translateY({last}px)}}to{{transform:translateY(68px)}}}}
@media (prefers-reduced-motion:reduce){{.packet{{display:none}}}}
</style>
<text class="head" x="71" y="24">Career Timeline</text><path d="M71 38h32" stroke="#e0444a" stroke-width="3"/>
<path d="M76 68V{last}" stroke="{line}" stroke-width="2"/>
{"".join(marks)}<circle class="packet" r="2.5" cx="76" cy="0" fill="#fff"/>{"".join(labels)}
</svg>
'''

if __name__ == "__main__":
    assert months("2025-10", "2026-03", date(2026, 12, 1)) == 5
    assert duration(13) == "1 year 1 month"
    for theme in THEMES:
        with open(f"timeline-{theme}.svg", "w", encoding="utf-8") as f:
            f.write(render(date.today(), theme))
