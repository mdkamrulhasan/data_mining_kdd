"""Generate the README's data-growth chart as light and dark SVGs.

Writes data-growth-light.svg and data-growth-dark.svg (the README shows the one
matching the reader's GitHub theme) and prints a WCAG contrast check for each
color against its background. Standard library only, no dependencies.

Usage (from the repo root):
    python3 assets/make_data_growth_chart.py            # writes into assets/
    python3 assets/make_data_growth_chart.py OUT_DIR    # writes elsewhere

To update the chart: edit `data` (year, zettabytes), FIRST_FORECAST (first
forecast year, drawn lighter), and LABELLED (years that get a value label),
then update the source line near the end and the README alt text to match.

Data: Statista (2024), volume of data created, captured, copied, and consumed
worldwide, 2010-2023 with forecasts for 2024-2028 (slide
presentation/F26/2.1_Data_Growth_Trend.pdf).
"""
import os
import sys

out_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
data = [(2010, 2), (2011, 5), (2012, 6.5), (2013, 9), (2014, 12.5), (2015, 15.5),
        (2016, 18), (2017, 26), (2018, 33), (2019, 41), (2020, 64), (2021, 84),
        (2022, 101), (2023, 123), (2024, 149), (2025, 182), (2026, 221),
        (2027, 291), (2028, 394)]
FIRST_FORECAST = 2024
LABELLED = {2010, 2020, 2023, 2028}

themes = {
    "light": dict(surface="#ffffff", text="#191919", muted="#666666", grid="#e5e5e5",
                  actual="#257de0", forecast="#84b9f3"),
    "dark": dict(surface="#0d1117", text="#efefef", muted="#9c9c9c", grid="#30363d",
                 actual="#338ced", forecast="#1757ac"),
}

W, H = 760, 360
L, R, T, B = 56, 20, 64, 44          # plot margins
pw, ph = W - L - R, H - T - B
ymax = 400
slot = pw / len(data)
bw = slot - 6                          # bar width, leaving a gap between bars
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def y(v):
    return T + ph - v / ymax * ph


def bar_path(x, top, w, base, r=4):
    """Bar with 4px rounded top corners, square at the baseline."""
    r = min(r, (base - top) / 2, w / 2)
    return (f"M{x:.1f},{base:.1f} V{top + r:.1f} Q{x:.1f},{top:.1f} {x + r:.1f},{top:.1f} "
            f"H{x + w - r:.1f} Q{x + w:.1f},{top:.1f} {x + w:.1f},{top + r:.1f} V{base:.1f} Z")


for name, c in themes.items():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'role="img" aria-labelledby="t d" font-family="{FONT}">',
         '<title id="t">Volume of data created, captured, copied, and consumed worldwide, 2010-2028</title>',
         '<desc id="d">Bar chart in zettabytes. 2 ZB in 2010, 64 ZB in 2020, 123 ZB in 2023; '
         'forecast 394 ZB in 2028. Source: Statista, 2024.</desc>',
         f'<rect width="{W}" height="{H}" rx="8" fill="{c["surface"]}"/>',
         f'<text x="{L}" y="26" font-size="16" font-weight="600" fill="{c["text"]}">'
         'Data created worldwide each year (zettabytes)</text>']
    # legend
    lx = L
    for label, key in (("Actual", "actual"), ("Forecast", "forecast")):
        s.append(f'<rect x="{lx}" y="38" width="12" height="12" rx="2" fill="{c[key]}"/>')
        s.append(f'<text x="{lx + 18}" y="48" font-size="12" fill="{c["muted"]}">{label}</text>')
        lx += 90
    # grid + y ticks
    for v in range(0, ymax + 1, 100):
        yy = y(v)
        s.append(f'<line x1="{L}" x2="{W - R}" y1="{yy:.1f}" y2="{yy:.1f}" stroke="{c["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{L - 8}" y="{yy + 4:.1f}" font-size="11" text-anchor="end" fill="{c["muted"]}">{v}</text>')
    # bars
    base = y(0)
    for i, (yr, v) in enumerate(data):
        x = L + i * slot + 3
        key = "forecast" if yr >= FIRST_FORECAST else "actual"
        s.append(f'<path d="{bar_path(x, y(v), bw, base)}" fill="{c[key]}"><title>{yr}: {v:g} ZB'
                 f'{" (forecast)" if key == "forecast" else ""}</title></path>')
        if yr in LABELLED:
            s.append(f'<text x="{x + bw / 2:.1f}" y="{y(v) - 6:.1f}" font-size="11" font-weight="600" '
                     f'text-anchor="middle" fill="{c["text"]}">{v:g}</text>')
        if yr % 2 == 0:
            s.append(f'<text x="{x + bw / 2:.1f}" y="{base + 16:.1f}" font-size="11" '
                     f'text-anchor="middle" fill="{c["muted"]}">{yr}</text>')
    s.append(f'<text x="{W - R}" y="{H - 8}" font-size="10" text-anchor="end" fill="{c["muted"]}">'
             'Source: Statista (2024). 1 zettabyte is about 1 billion terabytes.</text>')
    s.append('</svg>')
    open(f"{out_dir}/data-growth-{name}.svg", "w").write("\n".join(s) + "\n")


# WCAG contrast check of every color against its surface
def lum(h):
    rgb = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgb = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


for name, c in themes.items():
    for k in ("text", "muted", "actual", "forecast"):
        a, b = sorted([lum(c[k]), lum(c["surface"])], reverse=True)
        print(name, k, c[k], round((a + 0.05) / (b + 0.05), 2))
    a, b = sorted([lum(c["actual"]), lum(c["forecast"])], reverse=True)
    print(name, "actual vs forecast", round((a + 0.05) / (b + 0.05), 2))
