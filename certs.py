"""Certifications in the card's type. Edit CERTS, run: python certs.py"""
import re
from html import escape
from timeline import CARD, THEMES

# (short mark, full name, year), newest first
CERTS = [
    ("CCNA", "Cisco Certified Network Associate", "2026"),
    ("NSE 3", "Fortinet Network Security Associate", "2026"),
    ("Cybersecurity", "Google Career Certificate", "2025"),
    ("Cloud Associate", "Google Cloud Engineer track", "2024"),
]

def render(theme):
    ink, muted, line, _ = THEMES[theme]
    with open(CARD, encoding="utf-8") as f:
        fonts = "\n".join(re.findall(r"@font-face\{[^}]*\}", f.read()))
    rows = [f'<text class="head" x="71" y="24" fill="{ink}">Certificates</text><path d="M71 38h32" stroke="#e0444a" stroke-width="3"/>']
    for i, (mark, name, year) in enumerate(CERTS):
        y = 48 + i * 72
        if i:
            rows.append(f'<path d="M71 {y}h218" stroke="{line}"/>')
        rows.append(f'<text class="mark" x="71" y="{y+38}" fill="{"#e0444a" if i == 0 else ink}">{escape(mark)}</text>'
                    f'<text class="sub" x="289" y="{y+38}" text-anchor="end">{year}</text>'
                    f'<text class="sub" x="71" y="{y+58}">{escape(name)}</text>')
    h = 48 + len(CERTS) * 72
    label = escape("Certifications: " + "; ".join(f"{n}, {y}" for _, n, y in CERTS))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 {h}" width="360" height="{h}" role="img" aria-label="{label}">
<style>
{fonts}
svg{{font-family:"Segoe UI",CardSans,sans-serif}}
.head{{font-size:16px;font-weight:600}}
.mark{{font-size:22px;font-weight:600}}
.sub{{font-size:12px;fill:{muted}}}
</style>
{"".join(rows)}
</svg>
'''

if __name__ == "__main__":
    for theme in THEMES:
        with open(f"certs-{theme}.svg", "w", encoding="utf-8") as f:
            f.write(render(theme))
