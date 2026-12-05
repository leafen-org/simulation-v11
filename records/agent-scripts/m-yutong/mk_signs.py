import os, html
OUT = "$SIM_ROOT/persons/m-yutong/exports/signs"
NAVY, SEA, SAND, WHITE = "#1E3550", "#2F6F8F", "#E9C46A", "#FFFFFF"
ANCHOR = '<g fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"><circle cx="0" cy="-34" r="9"/><line x1="0" y1="-25" x2="0" y2="34"/><line x1="-18" y1="-12" x2="18" y2="-12"/><path d="M-30 10 Q-28 36 0 36 Q28 36 30 10"/></g>'
import re, unicodedata
def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")
def sign(name, line2, fname):
    # 2000 x 500 mm panel
    n = html.escape(name); l2 = html.escape(line2)
    fs = 190 if len(name) <= 14 else (160 if len(name) <= 20 else 130)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="2000mm" height="500mm" viewBox="0 0 2000 500">
<rect width="2000" height="500" fill="{NAVY}"/>
<rect x="0" y="430" width="2000" height="70" fill="{SAND}"/>
<g transform="translate(150,210) scale(2.2)">{ANCHOR.format(c=WHITE, w=5)}</g>
<text x="300" y="{240 + fs//3}" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif" font-weight="700" font-size="{fs}" fill="{WHITE}">{n}</text>
<text x="1940" y="478" text-anchor="end" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif" font-weight="600" font-size="44" fill="{NAVY}">{l2}</text>
<text x="60" y="478" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif" font-weight="500" font-size="36" fill="{NAVY}">Ondernemers Oosthaven</text>
</svg>'''
    open(os.path.join(OUT, fname), "w").write(svg)
def poster(name, fname, open_line="Christmas market · Kerstmarkt · Fri 18 Dec"):
    # A2 portrait 420 x 594 mm
    n = html.escape(name); ol = html.escape(open_line)
    fs = 46 if len(name) <= 12 else (38 if len(name) <= 16 else (32 if len(name) <= 20 else 28))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="594mm" viewBox="0 0 420 594">
<rect width="420" height="594" fill="{WHITE}"/>
<rect x="0" y="0" width="420" height="250" fill="{NAVY}"/>
<g transform="translate(210,92) scale(1.1)">{ANCHOR.format(c=SAND, w=4)}</g>
<text x="210" y="175" text-anchor="middle" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif" font-weight="800" font-size="38" fill="{WHITE}">We're open again</text>
<text x="210" y="222" text-anchor="middle" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif" font-weight="500" font-size="30" fill="{SAND}">Weer open</text>
<text x="210" y="340" text-anchor="middle" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif" font-weight="700" font-size="{fs}" fill="{NAVY}">{n}</text>
<line x1="90" y1="380" x2="330" y2="380" stroke="{SEA}" stroke-width="2"/>
<text x="210" y="425" text-anchor="middle" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif" font-weight="600" font-size="18" fill="{SEA}">{ol}</text>
<rect x="0" y="534" width="420" height="60" fill="{SAND}"/>
<text x="210" y="571" text-anchor="middle" font-family="Avenir Next, Helvetica Neue, Arial, sans-serif" font-weight="600" font-size="16" fill="{NAVY}">Ondernemers Oosthaven · together after Ilse</text>
</svg>'''
    open(os.path.join(OUT, fname), "w").write(svg)
signs = [("Tattoo studio Kompas","Open again"),("Bookshop Getij","Open again"),("Gallery Noorderlicht","Open again"),("Souvenir shop Vuurtoren","Open again"),("Fishmonger stall Markt","Verse vis · Open again"),("Hotel Kaap","Open from Sat 19 Dec"),("Gasthuis Meeuw","Open again")]
for nm, l2 in signs: sign(nm, l2, f"sign-{slug(nm)}.svg")
posters = ["Bike rental Oost","Laundry Schoon","Café Lantaarn","Bakery Brood & Zee","Grocery Oosthaven","Pharmacy Haven","Tattoo studio Kompas","Bookshop Getij","Gallery Noorderlicht","Souvenir shop Vuurtoren","Fishmonger stall Markt","Gasthuis Meeuw"]
for nm in posters: poster(nm, f"poster-{slug(nm)}.svg")
poster("Hotel Kaap", "poster-hotel-kaap.svg", "Open from Sat 19 Dec · Weer open za 19 dec")
print(sorted(os.listdir(OUT)))
